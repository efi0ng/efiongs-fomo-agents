# efiongs-fomo-agents

The workflow of the Efiong Factory Operating Model ([efiongs-fomo](https://github.com/efi0ng/efiongs-fomo)) as one versioned package: skills and agents that take a plan from an issue tracker (Linear) to a merged pull request. MIT licensed.

It is one person's working setup, published to learn from. [docs/joining.md](docs/joining.md) says what a project supplies and how to install it.

## What is here

| Folder | Holds |
| --- | --- |
| `skills/` | Ten `efiongs-fomo-*` skills: refinement, orchestration, quick fix, the Linear and pages clients, the system map launcher, quality, prose, brief to issue, and the optional project manager (it needs `herdr-desktop`, which is not here). |
| `agents/` | Eight `efiongs-fomo-*` subagents, one file each, in the keys Claude Code, OpenCode and PI (with `pi-subagents`) all load. |
| `docs/` | `joining.md` and `templates/`: a sample `AGENTS.md` and `factory.toml`. |
| `tests/` | The package's tests, run by `check`. |
| `changes/` | One file per pull request that changes the package, as `CONTRIBUTING.md` says. |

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
