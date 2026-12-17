#!/usr/bin/env python3
"""Render Ledger Forever's book from UI/Book.lua's layout and the addon's own Lua logic."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = Path(os.environ.get("FOREVER_CORE", ROOT.parent / "forever-core"))
sys.path.insert(0, str(CORE / "tools" / "wowmock"))
import wowmock  # noqa: E402

UI_ART_BUILD = "1.60.1.70124"
FONTS = wowmock.FONTS
# GameFontNormalHuge: SystemFont_Shadow_Huge1 (20) in the normal colour; wowmock has no entry for it.
FONTS["GameFontNormalHuge"] = wowmock.Font(wowmock.FRIZQT, 20, wowmock.NORMAL, (1, -1))

# UI/Book.lua: WIDTH x HEIGHT, PANEL_HEIGHT, ORDER_ROW, STAMP_ROW, STAMP_VISIBLE (UIParent allows the full width).
WIDTH, HEIGHT, PANEL_HEIGHT, ORDER_ROW, STAMP_ROW, STAMP_VISIBLE = 780, 560, 400, 48, 42, 5
LEFT_WIDTH = 270
RIGHT_WIDTH = WIDTH - LEFT_WIDTH - 46
MARGIN = 24
ICON = "interface/icons/inv_misc_book_11.blp"  # the TOC's X-Forever-Icon, which the book's portrait draws

# A mid-day character record, in the shape the addon saves. The Lua below runs the addon's own Ranks, Marks, Orders and
# NextZone modules over it: five stamps, two earlier orders and two levels paid, then today's orders with the
# discover order reached and the story order a third done. Quest and area counts the client would read are the
# context stubs (story quests done 11 against a baseline of 10, explored areas 7 against 5).
CHARACTER = "Thalindra"
LEVEL = 24
STORY_ZONE, DISCOVER_ZONE = 1437, 1440  # Wetlands, Ashenvale
# Elwynn Forest, Loch Modan, Westfall, Teldrassil, Darkshore: five Alliance zones, the visible rows of the pane.
STAMPS = {1429: "story", 1432: "story", 1436: "areas", 1438: "areas", 1439: "story"}
STAMP_LUA = ", ".join(f'[{zone}] = "{source}"' for zone, source in STAMPS.items())
LUA = f"""local ns = {{ Data = {{}}, Client = {{ MapLevels = function() end }} }}
for _, path in ipairs({{
    "Locales/enUS.lua", "Data/ZoneLevels.lua", "Data/Territory.lua", "Data/Areas.lua", "Logic/Zones.lua",
    "Logic/Ranks.lua", "Logic/Marks.lua", "Logic/Orders.lua", "Logic/NextZone.lua",
}}) do
    assert(loadfile(path))("LedgerForever", ns)
end
local char = {{ marks = 0, rank = 1, txns = {{}}, stamps = {{}} }}
for zone, source in pairs({{{STAMP_LUA}}}) do
    char.stamps[zone] = {{ at = 0, source = source }}
    ns.Marks.Pay(char, "stamp:" .. zone, "stamp")
end
for _, id in ipairs({{ "level:23", "level:24", "order:1:1", "order:1:2" }}) do
    ns.Marks.Pay(char, id, id:sub(1, 5) == "level" and "level" or "order")
end
char.orders = {{ resetAt = 100, list = {{
    {{ kind = "story", zone = {STORY_ZONE}, target = 3, baseline = 10, slot = 1, id = "order:100:1" }},
    {{ kind = "discover", zone = {DISCOVER_ZONE}, target = 2, baseline = 5, slot = 2, id = "order:100:2" }},
    {{ kind = "level", level = {LEVEL + 1}, target = 1, baseline = 0, slot = 3, id = "order:100:3" }},
}} }}
local ctx = {{
    level = {LEVEL},
    storyDone = function() return 11 end,
    explored = function() return 7 end,
}}
for _, order in ipairs(ns.Orders.Complete(char.orders, ctx)) do
    ns.Marks.Pay(char, order.id, "order")
end
local done, issued = ns.Orders.Count(char.orders)
local index = ns.Ranks.Index(char.marks)
local tier = ns.Ranks.Split(index)
local count = 0
for _ in pairs(char.stamps) do count = count + 1 end
local orders = 0
for id in pairs(char.txns) do orders = orders + (id:sub(1, 6) == "order:" and 1 or 0) end
print(table.concat({{ "card", char.marks, ns.Ranks.Name(index), ns.Ranks.NextThreshold(index),
    ns.Ranks.Name(index + 1), ns.Ranks.Fraction(char.marks), tier, count, orders, done, issued,
    ns.NextZone.Pick(ns.Zones.List(), {LEVEL}, 2, char.stamps) }}, "\\t"))
print("tiers\\t" .. table.concat(ns.Ranks.Names, "\\t"))
for _, order in ipairs(char.orders.list) do
    print(table.concat({{ "order", order.kind, order.zone or 0, order.level or 0, order.target,
        order.done and 1 or 0, ns.Orders.Progress(order, ctx) }}, "\\t"))
end
"""


def sample():
    """The numbers the book paints, from the addon's own modules."""
    result = subprocess.run(["luajit", "-e", LUA], cwd=ROOT, capture_output=True, text=True, check=True)
    rows = [line.split("\t") for line in result.stdout.splitlines()]
    card = dict(
        zip(
            "marks rank next_marks next_rank fraction tier stamps orders done issued next_zone".split(),
            rows[0][1:],
            strict=True,
        )
    )
    return {
        "card": card,
        "tiers": rows[1][1:],
        "orders": [
            {
                "kind": r[1],
                "zone": int(r[2]),
                "level": int(r[3]),
                "target": int(r[4]),
                "done": r[5] == "1",
                "progress": int(r[6]),
            }
            for r in rows[2:5]
        ],
    }


def zone_name(ui, zone):
    return ui.table("UiMap")[str(zone)]["Name_lang"]


def order_lines(ui, data):
    """UI/Book.lua PaintOrders through Ledger.OrderRows: name, then the zone or level and progress."""
    lines = []
    for order in data["orders"]:
        if order["kind"] == "story":
            name, sub = "Finish story quests", zone_name(ui, order["zone"])
        elif order["kind"] == "discover":
            name, sub = "Discover areas", zone_name(ui, order["zone"])
        else:
            name, sub = "Reach the next level", f"Level {order['level']}"
        lines.append((name, f"{sub} · {order['progress']} of {order['target']}", order["done"]))
    return lines


def inset(canvas, x, y, w, h):
    """InsetFrameTemplate: the marble Bg 2 units in, tiled, then the inner NineSlice."""
    marble = canvas.ui.texture("interface/framegeneral/ui-background-marble.blp")
    wowmock.tiled(canvas, marble, x + 2, y + 2, w - 4, h - 4, 256, 256)
    canvas.nine_slice(wowmock.INSET_FRAME_LAYOUT, x, y, w, h)


def bar(canvas, x, y, w, h, fraction):
    """UI/Style.lua Bar: the common-stat-bar-BG rim 2 left and right and 1 above and below, the gold fill inside."""
    ui = canvas.ui
    canvas.draw(ui.atlas("common-stat-bar-BG"), x - 2, y - 1, w + 4, h + 2)
    if fraction > 0:
        canvas.draw(ui.atlas("common-stat-bar-white"), x, y, w * fraction, h, color=(0.85, 0.68, 0.25, 1))


def book(ui, data):
    canvas = ui.canvas(WIDTH + 2 * MARGIN, HEIGHT + 2 * MARGIN)
    x, y = MARGIN, MARGIN
    fonts = FONTS
    card = data["card"]
    # PortraitFrameTemplate's Bg: the tiled rock from (2, 21) and the streaks along the top.
    rock = ui.texture("interface/framegeneral/ui-background-rock.blp")
    wowmock.tiled(canvas, rock, x + 2, y + 21, WIDTH - 4, HEIGHT - 23, rock.width / ui.scale, rock.height / ui.scale)
    streaks = ui.atlas("_UI-Frame-TopTileStreaks")
    canvas.draw(streaks, x + 6, y + 21, WIDTH - 8, streaks.height)
    canvas.text(x + 74, y + 34, f"{CHARACTER} · Level {LEVEL}", fonts["GameFontHighlight"])

    # BuildOrders: the left inset at (18, 70), title at (14, 12), rows from 40 down, reset line 14 from the bottom.
    left_x, top = x + 18, y + 70
    inset(canvas, left_x, top, LEFT_WIDTH, PANEL_HEIGHT)
    canvas.text(left_x + 14, top + 12, "Today's orders", fonts["GameFontNormalLarge"])
    for slot, (name, sub, done) in enumerate(order_lines(ui, data)):
        row_y = top + 40 + slot * ORDER_ROW
        name_font = fonts["GameFontNormal" if done else "GameFontHighlight"]
        canvas.text(left_x + 14, row_y, name, name_font)
        canvas.text(left_x + 14, row_y + name_font.height + 4, sub, fonts["GameFontHighlightSmall"])
    small = fonts["GameFontHighlightSmall"]
    canvas.text(left_x + 14, top + PANEL_HEIGHT - 14 - small.height, "New orders in 9 h 12 m", small)

    # BuildCard: right inset at (298, 70), 130 high.
    card_x = x + 18 + LEFT_WIDTH + 10
    inset(canvas, card_x, top, RIGHT_WIDTH, 130)
    huge, line = fonts["GameFontNormalHuge"], fonts["GameFontHighlight"]
    canvas.text(card_x + 14, top + 12, card["rank"], huge)
    totals_y = top + 12 + huge.height + 6
    canvas.text(
        card_x + 14, totals_y, f"{card['marks']} marks · {card['stamps']} stamps · {card['orders']} orders done", line
    )
    canvas.text(
        card_x + 14,
        totals_y + line.height + 4,
        f"Next: {card['next_rank']}  {card['marks']} of {card['next_marks']} marks",
        small,
    )
    bar(canvas, card_x + 14, top + 130 - 30 - 14, RIGHT_WIDTH - 28, 14, float(card["fraction"]))
    names = data["tiers"]
    widths = [canvas.text_width(name, small) for name in names]
    gap = max(0, (RIGHT_WIDTH - 28 - sum(widths)) / (len(names) - 1))
    offset = card_x + 14
    for number, (name, width) in enumerate(zip(names, widths, strict=True), 1):
        tier_font = fonts["GameFontNormalSmall" if number == int(card["tier"]) else "GameFontHighlightSmall"]
        canvas.text(offset, top + 130 - 10 - small.height, name, tier_font)
        offset += width + gap

    # BuildStamps: the pane at (298, 208), stamped zones first, then the next ones in zone order.
    pane_y = y + 208
    inset(canvas, card_x, pane_y, RIGHT_WIDTH, PANEL_HEIGHT - 138)
    canvas.text(card_x + 14, pane_y + 12, "Stamps", fonts["GameFontNormalLarge"])
    canvas.text(
        card_x + RIGHT_WIDTH - 14 - (RIGHT_WIDTH - 112),
        pane_y + 16,
        f"Next zone: {zone_name(ui, card['next_zone'])}",
        small,
        justify="RIGHT",
        width=RIGHT_WIDTH - 112,
    )
    stamped = [
        (zone, "Stamped, from explored areas" if source == "areas" else "Stamped")
        for zone, source in sorted(STAMPS.items())
    ]
    for index, (zone, sub) in enumerate(stamped[:STAMP_VISIBLE]):
        row_y = pane_y + 40 + index * STAMP_ROW
        name_font = fonts["GameFontNormal"]
        canvas.text(card_x + 14, row_y, zone_name(ui, zone), name_font)
        canvas.text(card_x + 14, row_y + name_font.height + 2, sub, small)

    # BuildBottom: the bar at (18, 12) from the bottom, 66 high, today's count, its bar, the marks and the Track button.
    bottom_y = y + HEIGHT - 12 - 66
    inset(canvas, x + 18, bottom_y, WIDTH - 36, 66)
    done, issued = int(card["done"]), int(card["issued"])
    canvas.text(x + 18 + 14, bottom_y + 8, f"Today's orders {done} of {max(issued, 3)}", fonts["GameFontNormalLarge"])
    bar_x, bar_y, bar_w = x + 18 + 14, bottom_y + 34, WIDTH - 480
    bar(canvas, bar_x, bar_y, bar_w, 14, done / issued if issued else 0)
    canvas.text(bar_x + bar_w + 14, bar_y + 7 - line.height / 2, f"+{done * 3} marks so far", line)
    wowmock.ui_panel_button(canvas, x + WIDTH - 18 - 12 - 150, bottom_y + 20, 150, 26, "Stop tracking orders")

    wowmock.portrait_frame_art(canvas, x, y, WIDTH, HEIGHT, ICON, "Ledger")
    return canvas


def main():
    ui = wowmock.Ui(build=UI_ART_BUILD, scale=2)
    output = ROOT / "docs" / "screenshots"
    output.mkdir(parents=True, exist_ok=True)
    data = sample()
    frame = book(ui, data)
    wowmock.scene(ui, [(frame, 0, 0)], margin=10).save(output / "book-day.png")
    print(output / "book-day.png")


if __name__ == "__main__":
    main()
