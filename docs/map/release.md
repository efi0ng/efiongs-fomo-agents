---
paths:
  - release.toml
  - .github/workflows/release.yml
  - factory-range.toml
---
# Release and change files

## What it is
How a merge to `main` becomes a package release, and how a pull request is made to ask for one.

* A change file is `changes/<name>.md`: the first line `MAJOR`, `MINOR` or `PATCH`, then the notes for whoever installs the package (`CONTRIBUTING.md`).
* `release.toml` at the root is the package's rule for the suite's `release` tool: `kind = "package"` and the `paths` a change file is asked for (`skills/`, `agents/`, `docs/templates/`, `package.json`; a trailing `/` is a folder). The tool refuses, writing nothing, without a readable one.
* `fomo release check --base REF`: run by `check` on pull requests; fails one that changes a file under `paths` without adding a valid change file (`changecheck:` lines).
* `fomo release prepare`: raises the highest `vX.Y.Z` by the largest bump among the change files, writes `CHANGELOG.md`, deletes the change files and writes the commit and tag messages; it refuses, writing nothing, on a bad first line, no notes, an existing tag or a version already in `CHANGELOG.md`. The tool is the suite's (`cmd/release`), used by both repositories.
* A merged pure pin PR brings its own `changes/pin-suite-<suite>.md`, so it releases the package like any change ([map launcher](map-launcher.md) has the pin PR and the pure-pin rule).
* `.github/workflows/release.yml`: on a push to `main` with change files, runs main's pinned `fomo` (`setup-fomo.sh`), commits and tags as the release App after secret and denylist scans, in one atomic push. The tag is the release; there is no GitHub Release.
* `factory-range.toml`: the Factory's range, the package releases every Factory host takes (the highest that fits, unless the host names its own version or range), in the syntax of a product's `[agents] package`. `fomo-agents install` reads it from `main`; it moves only by a reviewed pull request, so a breaking release reaches no Factory host until one allows it. It is not under `release.toml`'s `paths`: changing it makes no release.

## Runs on
GitHub Actions (`ubuntu-latest`).

## Used by
Every pull request that changes the package; sessions write change files and never a version, a changelog or a tag.

## Touches
[Commit hooks](commit-hooks.md) (the release's scans), [package layout](package-layout.md) (what counts as the package), [map launcher](map-launcher.md) (pin PRs).

## Gotchas
* A pin PR merged by the release App pushes to `main` and so starts this workflow once; nothing else in the pin path releases.
* The release commit's own push runs the workflow again and finds no change files.
* A published version is never replaced: a bad one is retracted and fixed in the next.

## Avoid
* A card whose paths take in `changes/`: every pull request would ask for it.

## Removed
None known.

## Quality
* **Invariants:**
  * Every `release` command refuses and writes nothing without a readable `release.toml` of a known kind (FOMO-110).
