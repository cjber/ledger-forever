# Changelog

What changed in each release, in the terms someone keeping a progress book would notice. Dates are UTC.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). The entries are prose rather than bare
Added/Fixed lists: what matters about a release is why the book now shows something different.

Each version's entry is also its release notes on GitHub, CurseForge and Wago. API changes other addons' authors need
go under an optional `### For addon authors` subsection after a version's player bullets.

## [1.0.1] - 2027-01-02

### Added

- **Patch notes in Addon Gazette.** With Addon Gazette installed, Ledger Forever's release notes show in game after each update. Without it nothing changes.

### Changed

- Ships with the same shared code as your other Forever addons, so they keep working together.

### Fixed

- The Defaults button in Ledger Forever settings now restores both order tracking and toasts.
- Stopping order tracking now hides the entire Ledger section, including its heading. Tracking orders again brings it back.

## [1.0.0] - 2026-12-17

<!-- discord-image: docs/screenshots/book.png -->

### Changed

- **A new icon: a bound ledger with a wax seal.** It is easier to pick out in the addon list and the addon compartment.

### Fixed

- **The Ledger section shows in the objective tracker when the column is short on room.** With a long quest list above it, the section no longer disappears while another addon's section keeps its place.
- **Opening the book no longer stalls a frame.** It reads explored areas only for the zones on screen, not for every zone.

## [0.1.20] - 2026-12-16

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.19] - 2026-12-15

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.18] - 2026-12-13

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.17] - 2026-12-11

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.16] - 2026-12-09

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.15] - 2026-12-09

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.14] - 2026-12-09

### Changed

- Ask QuestieDB for its current interface by name, so a QuestieDB update never breaks zone stories.
- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.13] - 2026-12-05

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.12] - 2026-12-04

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.11] - 2026-12-04

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.10] - 2026-11-29

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.9] - 2026-11-27

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.8] - 2026-11-26

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.7] - 2026-11-26

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.6] - 2026-11-25

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.5] - 2026-11-24

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.4] - 2026-11-23

### Changed

- Use the shared progress bar art in the Ledger book.
- Align order and stamp text with the section headings. The book names completed goals and ranks directly.

## [0.1.3] - 2026-11-22

### Fixed

- Clicking the Ledger tracker heading opens the book through the shared tracker controls.

## [0.1.2] - 2026-11-22

<!-- forever-core-sync -->

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.1] - 2026-11-22

### Changed

- Ships with the same shared code as your other Forever addons, so they keep working together.

## [0.1.0] - 2026-11-20

<!-- discord-image: docs/screenshots/book.png -->

### Added

- **Ledger Forever, first release.** One book for daily orders, a wax stamp for every zone whose story you finish and a cosmetic rank ladder fed by marks. `/ledger` opens it, and the orders also sit in the Forever column of the objective tracker. Toasts and the tracker section can each be turned off in settings. (cjber/forever-core#974)
