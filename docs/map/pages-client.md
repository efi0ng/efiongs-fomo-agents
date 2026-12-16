---
paths:
  - skills/efiongs-fomo-pages
---
# The pages client

## What it is
The client that publishes an HTML or Markdown page to a project's pages repository and prints its link: the suite's Go tool `pages`, run as `.fomo-bin/fomo pages` (source, tests and invariants in `efiongs-fomo`, `cmd/pages` and its `docs/map/pages.md`). The package holds only its caller, the pages skill.

* `pages` (the suite's tool, pinned in `skills/efiongs-fomo-map/scripts/tools-manifest.json`): `publish FILE --to ISSUE/NAME`, `remove`, `list`.
* Settings come from `efiongs-fomo-pages.toml` in the working folder or above it: `team`, `repository`, `base` and an optional `credential_helper` (`{checkout}` only; one naming the old Python placeholder exits 3).
* Exit codes: 0 done, 1 a bad request, 2 a wrong command line or no build for this machine, 3 nothing published or changed. The skill treats any exit but 0 and 1 as not published.

## Runs on
Windows x86-64, Linux x86-64 and macOS arm64, with no Python (the launcher downloads the tool). Elsewhere (Intel Mac, Linux or Windows arm64) the launcher exits 2 and the session attaches the file.

## Used by
The pages skill ([the skill](../../skills/efiongs-fomo-pages/SKILL.md)).

## Touches
The project's pages repository, by a shallow clone and a push, outside this package. [Map launcher](map-launcher.md) (the pin).

## Gotchas
* The skill names the command the pinned suite has: a release that changes the skill's command ships with the pin that carries it.
* The tool no longer fills the old Python placeholder: a project's `credential_helper` that names it must change before it installs this package.

## Avoid
* A page name or settings value that leaves its folder.
* A client behaviour copied here: the tool's own card holds it.

## Removed
The Python client script and its tests (package 2.x).

## Quality
Not assessed.
