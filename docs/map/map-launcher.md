---
paths:
  - skills/efiongs-fomo-map/scripts
  - .github/scripts/pincheck.py
  - .github/scripts/pin-stop.sh
  - .github/workflows/pin.yml
  - .github/workflows/automerge.yml
---
# The map launcher and its pin

## What it is
How a project runs the Factory's own tools, such as `map-check`, at a version it chooses.

* `scripts/tools.py run <tool> [args]`: runs the tool the pin names, downloading its binary for this platform from the `efiongs-fomo` release on first use.
* `scripts/tools-manifest.json`: the pin, a release's `manifest.json` copied verbatim: the suite tag and, per tool and platform, the file name and sha256.
* `tools.py pin latest|<tag>`: rewrites the pin and prints the version changes, a major one marked. `tools.py --version` prints the suite.

* The pin PR: a suite release dispatches `suite-released` with its tag (or a person runs `pin.yml` with a tag, which is also how a revert is made). `.github/workflows/pin.yml` runs `tools.py pin <tag>` as the release App, writes the change file and the one commit with `.github/scripts/pincheck.py`'s helpers, pushes `pin/suite-<tag>`, opens the PR and closes older open pin PRs with a comment naming it. A pin already at that suite stops quietly.
* A **pure pin** changes exactly the manifest and `changes/pin-suite-<suite>.md`, the manifest (status `modified`) byte for byte the `manifest.json` published with that suite release (the release made by the release App's bot user, and the asset uploaded by that same user), the change file (status `added`, never renamed in) and every commit message the text `pincheck.py` builds. `pincheck.py` is the only place that rule is written. Every pure pin counts, a revert and a tool's MAJOR move included.
* `.github/workflows/automerge.yml`: when `check` completes it merges a pin PR as the release App, through the REST merge endpoint with the head commit's sha, only if the PR is from a `pin/suite-*` branch of this repository opened by the release App, `check` succeeded on its current head commit and `pincheck.py` judged that same commit pure. Any other PR is left to the owner untouched. Otherwise the pin PR gets one comment and a review request.
* Every stop of either workflow (pin refused, push or PR failed, `check` red, not pure, merge refused) goes through `.github/scripts/pin-stop.sh`: one open GitHub issue per suite tag, `Pin of suite <tag> stopped`, assigned to the owner; a second stop comments on it. The owner's GitHub-to-Linear sync carries it into FOMO.
* The kinds of change that merge without the owner are listed once, on `efiongs-fomo`'s [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md); this card says only what makes a pin pure.

## Runs on
Windows, Mac and Linux with Python 3 (standard library only); the `check` workflow runs it on `ubuntu-latest`.

## Used by
The `check` workflow's map steps ([quality profile](quality-profile.md)) and any session checking a map.

## Touches
The `efiongs-fomo` releases on GitHub; a per-user cache (`AFT_CACHE` replaces its place).

## Gotchas
* A cached binary is used only when its sha256 is the pin's, checked on every use; otherwise it is downloaded again and replaced.
* A download whose sha256 differs from the pin is refused, never run.
* A `pin` run changes a file under this card's paths, so its commit edits this card or names it in a `Card-checked:` line.
* The merge workflow never checks out or runs the PR's code (it runs `main`'s `pincheck.py` on the PR as data) and merges only the sha `pincheck.py` judged; the release App's bypass skips the whole ruleset, so it checks what the ruleset would.
* The change file is the bump, a blank line, then `tools.py pin`'s version lines: `MAJOR` when a tool moves a MAJOR version, else `PATCH`. A pin commit carries no Linear trailer: pure means the fixed subject and at most one `Card-checked:` line.
* A MAJOR tool move gives a MAJOR package release, which a consumer's `^1.0.0` range does not take until a reviewed PR changes the range.
* The merge workflow stops quietly on a PR it does not own (a hand-made pin, a fork); only a pin PR it owns gets a comment and a stop issue.
* A pin merge pushes a change file to `main`, so [release](release.md) releases the package once; the release commit's own push finds no change files.
* The launcher exits 2 with a message on any refusal; the tool's own exit code otherwise.

## Avoid
* Editing `tools-manifest.json` by hand: `pin` replaces it whole.

## Removed
None known.

## Quality
* **Invariants:**
  * A pin PR merges without the owner only when it changes just the pin and its change file, the pin byte-equal to a published release (FOMO-100).
  * The merge workflow never checks out or runs the PR's code and merges only the sha `pincheck.py` judged (FOMO-100).
