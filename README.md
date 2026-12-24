# efiongs-fomo-agents

The workflow of the Efiong Factory Operating Model ([efiongs-fomo](https://github.com/efi0ng/efiongs-fomo)) as one versioned package: skills and agents that take a plan from an issue tracker (Linear) to a merged pull request. MIT licensed.

It is one person's working setup, published to learn from. [docs/joining.md](docs/joining.md) says what a project supplies and how to install it.

## Install

One route: `fomo-agents` places the package in the project's git-ignored `.fomo/` and `fomo-agents run <harness>` starts a session with it loaded, in Claude Code or OpenCode. [docs/joining.md](docs/joining.md) has the steps; the package is not installed by any other route.

## Releases

A merge to `main` with files in `changes/` makes a release. The `release` workflow raises the version by the largest bump among them (`0.0.0` before the first tag), writes `CHANGELOG.md` (newest first), deletes the change files and pushes an annotated tag `vX.Y.Z`. The tag is the release; there is no GitHub Release. A published version is never replaced: a bad one is retracted and fixed in the next. A release scans its commit and tag for secrets and denylist terms before one atomic push.

## The Factory's range

`factory-range.toml` on `main` holds the package releases that Factory hosts (the Droplet, its pods, the Factory's accounts) take: `package = "^5.0.0"` today, in the syntax of a product's `[agents] package`. A host takes the highest release in it unless its own host file names another version or range. A breaking release (a new major) reaches no Factory host until a reviewed pull request here raises the range; the file moves only by such a pull request.

## What is here

| Folder | Holds |
| --- | --- |
| `skills/` | Ten `efiongs-fomo-*` skills: refinement, orchestration, quick fix, the Linear and pages clients, the system map launcher, quality, prose, brief to issue, and the optional project manager (it needs `herdr-desktop`, which is not here). |
| `agents/` | Eight `efiongs-fomo-*` subagents, one file each, in the keys Claude Code and OpenCode load. |
| `docs/` | `joining.md` and `templates/`: a sample `AGENTS.md` and `factory.toml`. |
| `tests/` | The package's tests, run by `check`. |
| `changes/` | One file per pull request that changes the package, as `CONTRIBUTING.md` says; the release consumes them. |

A skill names its own files relative to its folder and a sibling skill's files by the sibling's name, so every install keeps the skills side by side. An agent loads the skills it needs by name and never names a path.

## Commit checks

Every commit is checked by two Git hooks in `.githooks/`, written in POSIX `sh`. A commit is refused when:

* [gitleaks](https://github.com/gitleaks/gitleaks) finds a secret in the staged changes;
* a staged file's name or content, the commit message, or the author or committer identity contains a term from a denylist;
* the author or committer email is not a `users.noreply.github.com` address;
* the denylist file is missing or empty.

The denylist is a plain text file kept outside this repository: one term per line, matched case-insensitively as plain text, `#` starts a comment. Turn the hooks on in each checkout before the first commit:

```
git config core.hooksPath .githooks
git config aft.denylist /path/to/denylist.txt
```

(`AFT_DENYLIST` in the environment works instead of `aft.denylist`.) `gitleaks` must be on `PATH`.
