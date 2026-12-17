<p align="center"><img src="https://raw.githubusercontent.com/cjber/ledger-forever/main/media/icon-400.png" width="96" alt=""></p>

<h1 align="center">Ledger Forever</h1>

<p align="center">
A progress book for WoW: Forever: three daily orders, a stamp for each zone you finish and a rank that grows as you play.<br>
<a href="https://github.com/cjber/ledger-forever/actions/workflows/ci.yml"><img src="https://github.com/cjber/ledger-forever/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<a href="https://github.com/cjber/ledger-forever/releases/latest"><img src="https://img.shields.io/github/v/release/cjber/ledger-forever" alt="Latest release"></a>
<br><br><a href="https://github.com/sponsors/cjber"><img src="docs/github-sponsors-button.png" alt="Sponsor me on GitHub"></a> <a href="https://ko-fi.com/cjber"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support me on Ko-fi"></a>
</p>

Ledger Forever keeps one book of your progress. Each day it gives you three orders drawn from where you are and what you are doing, stamps a zone once you finish its story, and pays marks for both into a rank. The orders also sit in the objective tracker.

## Known limitations

- Rewards are cosmetic. Nothing is sent to other players.
- Orders and stamps count what you do with the addon installed, plus quests your character finished before.
- Story stamps need the QuestieDB addon, which lists each zone's quests. Questie alone is not enough. Without it the book says so, and a zone is stamped once you have explored all of it.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/ledger-forever/main/docs/screenshots/book-day.png" width="640" alt="A generated preview of the Ledger book: today's orders, the rank card and the zone stamps"></p>

A generated preview: today's orders on the left, your rank and the stamps you have earned on the right.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/ledger-forever/main/docs/screenshots/tracker.png" width="320" alt="The Ledger section in the objective tracker with today's three orders"></p>

Captured in game: the same three orders in the objective tracker.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/ledger-forever/main/docs/screenshots/settings.png" width="480" alt="The Ledger Forever settings page with Show toasts, Track orders and Attach to quest tracker"></p>

Captured in game: turn toasts and the tracker section on or off in the game's AddOns options.

## Features

- **Daily orders.** Three orders a day: finish story quests in a nearby zone, discover areas in another, and reach your next level. They change at the daily reset.
- **Zone stamps.** A zone is stamped when you finish its story quests. A zone with no story is stamped once you have explored every area.
- **Next zone.** The stamps page names the next zone that suits your level.
- **Rank.** Marks raise a rank in six tiers, from Wanderer to Cartographer, each with three steps.
- **Tracker section.** Your orders in the objective tracker, with progress that updates as you play. Turn it off in settings.
- **Toasts.** A finished order or a new rank shows a toast that opens the book.

## How marks work

A finished order pays 3 marks, a zone stamp 10 and each new level 1. Each one pays once, so a reload or a repeat never counts twice. The rank card shows how many marks the next step needs.

## Install

Download the zip from [Releases](https://github.com/cjber/ledger-forever/releases) and extract the `LedgerForever` folder into `World of Warcraft/_forever_/Interface/AddOns/`. It carries its own copy of ForeverCore, so nothing else is needed. Install QuestieDB as well for story stamps.

## Usage

Type `/ledger` (or `/ledgerforever`), or click Ledger Forever in the addon compartment, to open the book. Its options are under Options > AddOns > Forever addons > Ledger Forever.

- `/ledger` opens the book.
- `/ledger report` shows a report to copy into a bug report.
- `/ledger issue` shows a filled-in GitHub issue link for a bug or a feature request.

Translated into German, Spanish, French, Korean, Brazilian Portuguese, Russian and Chinese by machine. Corrections are welcome as a pull request or through the [translation form](https://github.com/cjber/ledger-forever/issues/new?template=translation.yml).

## Works alongside

Story stamps read QuestieDB, the quest data Questie installs alongside it, when it is there. The Ledger section takes its own place in the objective tracker beside the other Forever addons' sections.

<!-- forever-family:start -->

## The Forever addons

Each one works on its own, and they work together when you install more than one.

| Addon | What it does | Issues |
|---|---|---|
| [Shortest Path Forever](https://www.curseforge.com/wow/addons/shortest-path-forever) | Plans journeys on foot, by air, by sea and through portals, with directions in the tracker. | [Issues](https://github.com/cjber/shortest-path-forever/issues) |
| [Adventure Guide Forever](https://www.curseforge.com/wow/addons/adventure-guide-forever) | Suggests quests for your level and routes you from one to the next. | [Issues](https://github.com/cjber/adventure-guide-forever/issues) |
| [SkillUp Forever](https://www.curseforge.com/wow/addons/skillup-forever) | Shows skill-up chances, recipe costs and levelling routes in the Professions window. | [Issues](https://github.com/cjber/skillup-forever/issues) |
| [Legacy Forever](https://www.curseforge.com/wow/addons/legacy-forever) | Shows your unfinished Legacy challenges on the world map and tracks the ones you choose. | [Issues](https://github.com/cjber/legacy-forever/issues) |
| [Tweaks Forever](https://www.curseforge.com/wow/addons/tweaks-forever) | Adds quest automation, rare alerts and merchant options to the game's settings. | [Issues](https://github.com/cjber/tweaks-forever/issues) |
| [Field Guide Forever](https://www.curseforge.com/wow/addons/field-guide-forever) | Keeps a cosmetic journal of the creatures you kill, zone by zone. | [Issues](https://github.com/cjber/field-guide-forever/issues) |
| [Commissions Forever](https://www.curseforge.com/wow/addons/commissions-forever) | Lists your commission turn-ins, the materials in your bags and the next NPC to visit. | [Issues](https://github.com/cjber/commissions-forever/issues) |
| [Macro Assist Forever](https://www.curseforge.com/wow/addons/macro-assist-forever) | Adds a macro window with every macro in one list, a mono editor with live checks, and history. | [Issues](https://github.com/cjber/macro-assist-forever/issues) |

Bug reports, feature requests and pull requests are welcome on each addon's GitHub. Everyone whose report or idea ships is thanked by name on the Thanks page in game, in the store page and in the changelog, unless they ask not to be.

For help, ideas and each day's release notes, join [cjber's Workshop on Discord](https://discord.gg/FpHugGxRJY).

<!-- forever-family:end -->

## Development

```sh
python3 tools/doctor.py        # every tool pin, with a fix for each problem
python3 tools/gate.py          # the fast local gate; set FOREVER_CORE to a forever-core checkout in a worktree
tools/typecheck.sh             # LuaLS and the multi-value lint; CI runs it in full
```

**Releasing:** run `python3 tools/changelog.py release X.Y.Z` to gather the `changes/*.md` notes into the changelog, then `git tag -s vX.Y.Z && git push --tags`.

**Contributing:** read [CONTRIBUTING.md](https://github.com/cjber/.github/blob/main/CONTRIBUTING.md) and this repository's [AGENTS.md](AGENTS.md). Report security problems privately, as [SECURITY.md](https://github.com/cjber/.github/blob/main/SECURITY.md) says.

## Credits

Zone areas and factions are generated from the Forever client's own tables, read through [wago.tools](https://wago.tools), and zone levels from the original game's published ranges where the client has none. Story quests come from [QuestieDB](https://github.com/Questie/QuestieDB), read in game and never copied.

<!-- forever-credits:start -->

Thanks to everyone who reports a bug or asks for a feature.

<!-- forever-credits:end -->

## Licence

GPL-3.0-or-later. Every input, its pin and licence, and what ships: [THIRD_PARTY.md](THIRD_PARTY.md).

Made by Cillian Berragan · [cillian.dev](https://cillian.dev) · [GitHub](https://github.com/cjber)

Built with AI assistance.
