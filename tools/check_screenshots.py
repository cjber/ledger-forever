#!/usr/bin/env python3
"""Check that each README screenshot still matches its scene inputs."""

from pathlib import Path

from forever_tools.screens import files, main

ROOT = Path(__file__).resolve().parents[1]
BOOK_SOURCES = [
    "tools/screenshots.py",
    "UI/Book.lua",
    "UI/Style.lua",
    "Logic/Ranks.lua",
    "Logic/Marks.lua",
    "Logic/Orders.lua",
    "Logic/NextZone.lua",
    "Logic/Zones.lua",
    "Locales/enUS.lua",
]
BOOK_DATA = ["Data/Areas.lua", "Data/Territory.lua", "Data/ZoneLevels.lua"]


def book() -> bytes:
    """The book's sources, and the generated data without its comment lines: the header's build pin draws nothing."""
    data = "".join(
        line
        for name in BOOK_DATA
        for line in (ROOT / name).read_text(encoding="utf-8").splitlines(keepends=True)
        if not line.startswith("--")
    )
    return files(ROOT, BOOK_SOURCES) + data.encode()


SCENES = {
    "book-day.png": book,
    # In-game captures: stale when the surface they show changes.
    "tracker.png": lambda: files(ROOT, ["UI/Tracker.lua"]),
    "settings.png": lambda: files(ROOT, ["UI/Settings.lua"]),
}

if __name__ == "__main__":
    raise SystemExit(main(ROOT / "docs" / "screenshots", SCENES))
