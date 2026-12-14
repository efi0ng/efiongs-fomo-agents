---
paths:
  - skills/efiongs-fomo-map/scripts
---
# The map launcher and its pin

## What it is
How a project runs the Factory's own tools, such as `map-check`, at a version it chooses.

* `scripts/tools.py run <tool> [args]`: runs the tool the pin names, downloading its binary for this platform from the `efiongs-fomo` release on first use.
* `scripts/tools-manifest.json`: the pin, a release's `manifest.json` copied verbatim: the suite tag and, per tool and platform, the file name and sha256.
* `tools.py pin latest|<tag>`: rewrites the pin and prints the version changes, a major one marked. `tools.py --version` prints the suite.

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
* The launcher exits 2 with a message on any refusal; the tool's own exit code otherwise.

## Avoid
* Editing `tools-manifest.json` by hand: `pin` replaces it whole.

## Removed
None known.

## Quality
Not assessed.
