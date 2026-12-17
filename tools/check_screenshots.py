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
    "Data/Areas.lua",
    "Data/Territory.lua",
    "Data/ZoneLevels.lua",
    "Locales/enUS.lua",
]
SCENES = {
    "book-day.png": lambda: files(ROOT, BOOK_SOURCES),
    # In-game captures: stale when the surface they show changes.
    "tracker.png": lambda: files(ROOT, ["UI/Tracker.lua"]),
    "settings.png": lambda: files(ROOT, ["UI/Settings.lua"]),
}

if __name__ == "__main__":
    raise SystemExit(main(ROOT / "docs" / "screenshots", SCENES))
