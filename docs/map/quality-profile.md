---
paths:
  - .github/workflows/check.yml
  - tests/pkgtests/nopython_test.go
---
# The quality profile

## What it is
This repository's test level and check steps. The ranking, the principles and what only the owner checks are `efiongs-fomo`'s: its [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md) and [principles](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/principles.md); this card copies none of them.

* **Test level**: `go test ./...` (the package tests in `tests/pkgtests`, a test-only Go module at the root).
* **The `check` workflow** (`.github/workflows/check.yml`) runs, in order: `setup-fomo.sh` (the `fomo` the pull request's own pin names); `go test -v ./...` (after `actions/setup-go`; `-v` shows the `fetch-fomo.sh` tests ran); `fomo fomo-agents check-package`; `fomo release check --base origin/<base>` (pull requests); `fomo map-check check`; `fomo map-check coupling --base origin/<base>` (pull requests, not on a draft); `sh tests/hooks/denylist_scan_test.sh`; a secret scan of the full history; a denylist scan of the full history. The last two are the ones a prose commit can fail.
* The changes that merge without the owner's approval are listed on `efiongs-fomo`'s quality profile (linked above); [map launcher](map-launcher.md) says what makes a pin pure and how it merges.
* **The review run at Shipping** is not a `check` step: `review.toml` at the root is its config (one `gotest` entry, catch folder `catch`, where the review writes Go tests), and `AGENTS.md` ("Review run at Shipping") gives the recipe link and this repository's prose excludes.
* The change, map and package steps run through `fomo` ([map-launcher](map-launcher.md)), so they use the pinned `release`, `map-check` and `fomo-agents`. `check` runs no Python.
* **No Python**: `tests/pkgtests/nopython_test.go` fails `check` for a tracked Python file (a source, notebook or project file, or a first line that runs python), with no exception list; the rule is the one of `efiongs-fomo`'s `internal/nopython`. The review run's catching tests are Go tests in `catch/`.

## Runs on
GitHub Actions (`ubuntu-latest`).

## Used by
Every plan on this repository: executors before running tests, and the pull request's `check` as the gate.

## Touches
[Release](release.md) (the change-file check), [commit hooks](commit-hooks.md) (the scans), [map launcher](map-launcher.md) (the map steps).

## Gotchas
* `coupling` needs the full history (`fetch-depth: 0`) and `base_ref`, which a push to `main` lacks: it runs on pull requests only, and its failure fails the job. A draft skips it, since its cards may still be on the way; `check.yml` runs on `ready_for_review` too, so marking a pull request ready runs it (owner, 2026-12-30).
* On a draft the job is named `check (draft)`, so a draft never has the required status `check`.
* A bad `Card-checked:` line fails the pull request's `check`; no commit hook judges it.
* `review.toml` has a `[model_login]` table (`subject = "models.login"`): the model login is asked for over the broker, and `model_key_env` is only the paid fallback. A `review` release older than the package's pin (0.9.0) refuses that table.
* A branch's paid review run uses the branch's own `review.toml` but refuses caps above `origin/main`'s file and a dropped `[model_login]`; nothing is compared when the base has no such file.
* Until the Monitor that answers the login is released and the CI box's broker is remade, a review here prints `review: not run (<reason>)` and the branch gets the plan challenger in branch mode.

## Avoid
* Listing the checks again in `AGENTS.md`: it points here.
* Copying `efiongs-fomo`'s ranking, principles or owner checks here: link them.
* Raising a cap in `review.toml` or dropping `[model_login]` to get a review through: the run refuses it against `origin/main`'s file; a raise is a pull request the owner approves.

## Removed
None known.

## Quality
* **What matters most:** the ranking is `efiongs-fomo`'s (linked above), unchanged; this card is where this repository's checks are listed once.
* **Invariants:**
  * This repository's ranking, principles and owner checks are efiongs-fomo's; this card links to them and never copies them.
* **Evidence a change needs:** a diff review, `map-check check` and `coupling` with 0 problems; a change to `check.yml` is proved by its own pull request run.
* **Only the owner checks:** see `efiongs-fomo`'s quality profile.
