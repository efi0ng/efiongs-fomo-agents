# Contributing

Turn the git hooks on in every clone before the first commit. Place the launcher first (see the README, "Commit checks"), then:

```
git config aft.denylist /path/to/denylist.txt
.fomo-bin/fomo hooks on
```

A clone that still has `core.hooksPath` set runs `git config --unset core.hooksPath` first.

Do not bypass them with `--no-verify`.

## A checkout's identity

A Factory checkout names its identity in its own `.env`, one line: `FOMO_IDENTITY=agent-eva`. The Factory's commands (the Linear client among them) then read `secrets.agent-eva.env` and `settings.agent-eva.env` from the Factory's secrets folder (`efiongs-fomo`'s [factory folders](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/factory-folders.md)); without that line they find no login. `settings.agent-eva.env` is for what is not secret, the GitHub App's client id and key file path, and wins over the secrets file. Git ignores `.env` (`.gitignore`), so it is never committed.

Changes go in through a pull request. It needs the `check` workflow green and one approval from the repository owner; it is then merged with a merge commit. The changes that merge without the owner are listed on `efiongs-fomo`'s [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md); a pure pin PR opened by the release App is one (see the [map launcher card](docs/map/map-launcher.md)).

## Change files

A pull request that changes `skills/`, `agents/`, `docs/templates/` or `package.json` adds a file `changes/<name>.md`: the first line is `MAJOR`, `MINOR` or `PATCH`, then the notes for whoever installs the package. `check` runs `fomo release check` (rule: `release.toml`) and refuses the pull request without one. Do not edit a version number or a changelog by hand: the release does.

## Tests

To run the map check as `check` does, with the `fomo` of this checkout's own pin: `sh .github/scripts/setup-fomo.sh .`, then (with the `PATH` it prints) `fomo map-check check` and `fomo map-check coupling --base origin/main`. `go test ./...` runs the package's own content tests (`tests/pkgtests`, a test-only module). `fomo fomo-agents check-package` checks the agent headers, `package.json` and bundled paths. `sh tests/hooks/denylist_scan_test.sh` tries the workflows' denylist scan with a made-up term.

## Agents

One file per agent in `agents/`, named `<name>.md`. Its header holds only keys the harnesses accept: `name` (equal to the file name), `description`, `mode: subagent`, a flat `permission` map without bash rules, and `disallowedTools` (Claude Code only) for the read-only agents. No `tools`, no `model`. The body is the agent's full text. It loads a skill by name and names no skill folder.
