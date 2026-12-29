---
paths:
  - skills/efiongs-fomo-map/scripts
  - .github/scripts/fetch-fomo.sh
  - tests/pkgtests/fetchfomo_test.go
  - .github/scripts/setup-fomo.sh
  - .github/scripts/pin-stop.sh
  - .github/workflows/pin.yml
  - .github/workflows/automerge.yml
  - caretaker.toml
  - caretaker-review.toml
  - review.toml
---
# The map launcher and its pin

## What it is
How a project runs the Factory's own tools, such as `map-check`, at a version it chooses.

* `.fomo-bin/fomo <tool> [args]` (the Go launcher `fomo` of `efiongs-fomo`, placed in a checkout by `fomo-agents install`): runs the tool the pin names, downloading its binary for this platform from the `efiongs-fomo` release on first use. The map skill and the card format call it as `.fomo-bin/fomo map-check ...`.
* `scripts/tools-manifest.json`: the pin, a release's `manifest.json` copied verbatim: the suite tag and, per tool and platform, the file name and sha256. `fomo` reads it from the `.fomo/` beside its own folder.
* `fomo pin --manifest <file> latest|<tag>`: rewrites the pin and prints the version changes, a major one marked. `fomo --version` prints the launcher's version and the pinned suite.
* First download: a clone with no launcher runs the script each suite release publishes (`first-download.sh`, `first-download.ps1` of `efiongs-fomo`), saved to a file first, as [the joining guide](https://github.com/efi0ng/efiongs-fomo-agents/blob/main/docs/joining.md) shows. `.github/scripts/fetch-fomo.sh` fetches the `fomo` of a given suite for the workflows; `tests/pkgtests/fetchfomo_test.go` runs it against a local stub.
* The map caretaker's settings for this repository (the tool is `efiongs-fomo`'s [map-caretaker](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/map-caretaker.md)): its schedule in `factory.toml` `[[daemon.caretaker]]`, what it may change in `caretaker.toml`, its pod session in `caretaker-review.toml`.

* `.github/scripts/setup-fomo.sh CHECKOUT`: how each workflow gets `fomo`. It fetches the `fomo` of the suite CHECKOUT's pin names (`fetch-fomo.sh`, checked against that release's manifest), puts it at `$RUNNER_TEMP/x/.fomo-bin/fomo`, links `$RUNNER_TEMP/x/.fomo` to CHECKOUT (the pin is read only from the `.fomo/` beside the program's folder) and adds the folder to the PATH. `check.yml` uses the pull request's checkout (its own pin tests it); `pin.yml`, `automerge.yml` and `release.yml` use `main`'s.
* The pin PR: a suite release dispatches `suite-released` with its tag (or a person runs `pin.yml` with a tag, which is also how a revert is made). `.github/workflows/pin.yml` runs `main`'s pinned `fomo` (not the suite being pinned) as `fomo pin --manifest ... --change-dir changes --message ... <tag>` as the release App, which writes the pin, `changes/pin-suite-<tag>.md` and the commit message, then pushes `pin/suite-<tag>`, opens the PR and closes older open pin PRs with a comment naming it. A pin already at that suite stops quietly.
* A **pure pin** changes exactly the manifest and `changes/pin-suite-<suite>.md`, the manifest (status `modified`) byte for byte the `manifest.json` published with that suite release (the release made by the release App's bot user, and the asset uploaded by that same user), the change file (status `added`, never renamed in) and every commit message the text `fomo pin` writes. `fomo pin check` and `fomo pin` (one Go package, `internal/pin` of the suite) are the only place that rule is written. Every pure pin counts, a revert and a tool's MAJOR move included.
* `.github/workflows/automerge.yml`: when `check` completes it merges a pin PR as the release App, through the REST merge endpoint with the head commit's sha, only if the PR is from a `pin/suite-*` branch of this repository opened by the release App, `check` succeeded on its current head commit and `fomo pin check` (main's pinned `fomo`, its bot name from `fomo pin release-bot`) judged that same commit pure. Any other PR is left to the owner untouched. Otherwise the pin PR gets one comment and a review request.
* Every stop of either workflow (pin refused, push or PR failed, `check` red, not pure, merge refused, the `fomo` setup or the pull request search failed) goes through `.github/scripts/pin-stop.sh`: one open GitHub issue per suite tag, `Pin of suite <tag> stopped`, assigned to the owner; a second stop comments on it. The owner's GitHub-to-Linear sync carries it into FOMO.
* The kinds of change that merge without the owner are listed once, on `efiongs-fomo`'s [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md); this card says only what makes a pin pure.

## Runs on
Windows, Mac and Linux; `fomo` is a Go binary of the suite. The `check` workflow runs on `ubuntu-latest`.

## Used by
The `check` workflow's map steps ([quality profile](quality-profile.md)) and any session checking a map.

## Touches
The `efiongs-fomo` releases on GitHub; a per-user cache (`AFT_CACHE` replaces its place).

## Gotchas
* A cached binary is used only when its sha256 is the pin's, checked on every use; otherwise it is downloaded again and replaced.
* A download whose sha256 differs from the pin is refused, never run.
* Each workflow runs a `fomo` after checking its sha256 against its release's manifest, the trust the pin itself has: a release that shipped a bad `fomo` could ship any tool. `check` runs the pull request's pin, so a pin that breaks `release check` or `map-check` fails its own `check` and waits for the owner (a revert to a suite older than v0.20261216.2 is merged by the owner as admin, and then costs more: main's `fomo` lacks `pin --change-dir`, `pin release-bot`, `release` and `check-package`, so pin, release and automerge fail and every PR's `check` is red until a forward pin is made by hand: a hand-made pin PR merged as admin).
* A `pin` run changes a file under this card's paths, so its commit edits this card or names it in a `Card-checked:` line.
* The merge workflow never checks out or runs the PR's code (it runs `main`'s `fomo pin check` on the PR as data) and merges only the sha it judged; the release App's bypass skips the whole ruleset, so it checks what the ruleset would.
* The change file is the bump, a blank line, then `fomo pin`'s version lines (one Go package writes it and judges it): `MAJOR` when a tool moves a MAJOR version, else `PATCH`. A pin commit carries no Linear trailer: pure means the fixed subject and at most one `Card-checked:` line.
* A MAJOR tool move gives a MAJOR package release, which a consumer's `^1.0.0` range does not take until a reviewed PR changes the range.
* A stop before a pull request is found has no PR number: pin-stop.sh then opens or comments on the issue only, with no PR comment or review request (decision: the issue is the owner's signal).
* The merge workflow stops quietly on a PR it does not own (a hand-made pin, a fork); only a pin PR it owns gets a comment and a stop issue.
* A pin merge pushes a change file to `main`, so [release](release.md) releases the package once; the release commit's own push finds no change files.
* The launcher exits 2 with a message on any refusal; the tool's own exit code otherwise. `fetch-fomo.sh` exits 4 for a suite with no `fomo` for the platform, 2 for a refusal; either fails the workflow.
* `caretaker-review.toml`'s `install` and `check` are adapted copies of `review.toml`'s, and no test compares them: change both files together.
* The caretaker pod's setup downloads `docs/map/principles.md` from `efiongs-fomo`'s `main`: without that file there, every audit here stops.

## Avoid
* Editing `tools-manifest.json` by hand: `pin` replaces it whole.
* A workflow step that runs the pull request's own code on the merge path: automerge runs only `main`'s `fomo`.

## Removed
`scripts/tools.py` (the Python form of the launcher) and its tests, `tests/map`: `fomo` replaced them (VRL-1359).

The joining guide's one-line first download, which hook messages may still call the "first-download line": the published first-download script replaced it (VRL-1359).

## Quality
* **Invariants:**
  * A pin PR merges without the owner only when it changes just the pin and its change file, the pin byte-equal to a published release (FOMO-100).
  * The merge workflow never checks out or runs the PR's code and merges only the sha `fomo pin check` judged (FOMO-100).
