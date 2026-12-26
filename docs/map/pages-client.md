---
paths:
  - skills/efiongs-fomo-pages
---
# The pages client

## What it is
The command that publishes an HTML or Markdown page to a project's pages repository and prints its link: the suite's Go tool `pages`, run as `.fomo-bin/fomo pages` (source, tests and behaviour in `efiongs-fomo`, `cmd/pages` and its `docs/map/pages.md`). The package holds only its caller, the pages skill.

* `pages` (the suite's tool, pinned in `skills/efiongs-fomo-map/scripts/tools-manifest.json`): `publish FILE --to ISSUE/NAME`, `remove`, `list`.
* The project supplies `efiongs-fomo-pages.toml` in its working folder or above it (`team`; optional `repository`, `base`, `credential_helper`). A missing `repository` or `base` comes from the Factory's `settings.env` (`PAGES_REPOSITORY`, `PAGES_BASE`; FOMO-393).

## Runs on
Windows x86-64, Linux x86-64 and macOS arm64, with no Python (the launcher downloads the tool). Elsewhere the launcher exits 2 and the session attaches the file.

## Used by
The pages skill ([the skill](../../skills/efiongs-fomo-pages/SKILL.md)).

## Touches
The project's pages repository, outside this package. [Map launcher](map-launcher.md) (the pin).

## Gotchas
* The skill names the command the pinned suite has: a release that changes the skill's command ships with the pin that carries it.
* The tool no longer fills `{python}` in `credential_helper`: a project's helper that names it exits 3 until changed (FOMO-109).

## Avoid
* A client behaviour copied here: the tool's own card holds it.

## Removed
The Python client script `skills/efiongs-fomo-pages/scripts/pages.py` and its tests (package 2.x; FOMO-109).

## Quality
* **Invariants:**
  * Any exit but 0 and 1 means not published; the session attaches the file to the issue (FOMO-109).
