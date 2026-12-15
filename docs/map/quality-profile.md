---
paths:
  - .github/workflows/check.yml
---
# The quality profile

## What it is
This repository's test level and check steps. The ranking, the principles and what only the owner checks are `efiongs-fomo`'s: its [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md) and [principles](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/principles.md); this card copies none of them.

* **Test level**: `python -m pytest -q tests`.
* **The `check` workflow** (`.github/workflows/check.yml`) runs, in order: `python -m pytest -q tests`; the change-file check (pull requests); `map-check check`; `map-check coupling --base origin/<base>` (pull requests); `sh tests/hooks/hooks_test.sh`; `sh tests/hooks/denylist_scan_test.sh`; a secret scan of the full history; a denylist scan of the full history. The last two are the ones a prose commit can fail.
* The changes that merge without the owner's approval are listed on `efiongs-fomo`'s quality profile (linked above); [map launcher](map-launcher.md) says what makes a pin pure and how it merges.
* **The review run at Shipping** is not a `check` step: `review.toml` at the root is its config (one `pytest` entry, catch folder `tests/catch`), and `AGENTS.md` ("Review run at Shipping") gives the recipe link and this repository's prose excludes.
* The map steps run through the launcher ([map-launcher](map-launcher.md)), so they use the pinned `map-check`.

## Runs on
GitHub Actions (`ubuntu-latest`).

## Used by
Every plan on this repository: executors before running tests, and the pull request's `check` as the gate.

## Touches
[Release](release.md) (the change-file check), [commit hooks](commit-hooks.md) (the scans), [map launcher](map-launcher.md) (the map steps).

## Gotchas
* `coupling` needs the full history (`fetch-depth: 0`) and `base_ref`, which a push to `main` lacks: it runs on pull requests only, and its failure fails the job.
* A bad `Card-checked:` line fails the pull request's `check`; no commit hook judges it.

## Avoid
* Listing the checks again in `AGENTS.md`: it points here.
* Copying `efiongs-fomo`'s ranking, principles or owner checks here: link them.

## Removed
None known.

## Quality
* **What matters most:** the ranking is `efiongs-fomo`'s (linked above), unchanged; this card is where this repository's checks are listed once.
* **Invariants:**
  * This repository's ranking, principles and owner checks are efiongs-fomo's; this card links to them and never copies them.
* **Evidence a change needs:** a diff review, `map-check check` and `coupling` with 0 problems; a change to `check.yml` is proved by its own pull request run.
* **Only the owner checks:** see `efiongs-fomo`'s quality profile.
