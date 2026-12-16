# Contributing

Turn the commit hooks on in every checkout before the first commit (see the README, "Commit checks"):

```
git config core.hooksPath .githooks
git config aft.denylist /path/to/denylist.txt
```

Do not bypass them with `--no-verify`.

Changes go in through a pull request. It needs the `check` workflow green and one approval from the repository owner; it is then merged with a merge commit. The changes that merge without the owner are listed on `efiongs-fomo`'s [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md); a pure pin PR opened by the release App is one (see the [map launcher card](docs/map/map-launcher.md)).

## Change files

A pull request that changes `skills/`, `agents/`, `docs/templates/` or `package.json` adds a file `changes/<name>.md`: the first line is `MAJOR`, `MINOR` or `PATCH`, then the notes for whoever installs the package. `check` runs `fomo release check` (rule: `release.toml`) and refuses the pull request without one. Do not edit a version number or a changelog by hand: the release does.

## Tests

To run the map check as `check` does, with the `fomo` of this checkout's own pin: `sh .github/scripts/setup-fomo.sh .`, then (with the `PATH` it prints) `fomo map-check check` and `fomo map-check coupling --base origin/main`. `go test ./...` runs the package's own content tests (`tests/pkgtests`, a test-only module); `python -m pytest -q tests/map` runs the Python tests not yet ported. `fomo fomo-agents check-package` checks the agent headers, `package.json` and bundled paths. `sh tests/hooks/hooks_test.sh` and `sh tests/hooks/denylist_scan_test.sh` try the hooks and the denylist scan with made-up terms.

## Agents

One file per agent in `agents/`, named `<name>.md`. Its header holds only keys the harnesses accept: `name` (equal to the file name), `description`, `mode: subagent`, `inheritSkills: true`, a flat `permission` map without bash rules, and `disallowedTools` (Claude Code only) for the read-only agents. No `tools`, no `model`. `pi-subagents` reads `inheritSkills` to give children PI's skills. OpenCode loopback requests exclude the key. Claude Code plugin validation passes with it; a live Claude Code turn is still an owner PR check. The body is the agent's full text. It loads a skill by name and names no skill folder.
