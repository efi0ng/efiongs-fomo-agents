# Joining

A project adopts the model by installing the workflow package: ten skills and eight agents. Read the model and what you supply first, then install.

## The model in five lines

1. A person agrees a plan with an agent; agents build it, test it and submit it as a pull request; the person approves.
2. Plans, steps and their status live in the issue tracker (Linear), not in the repository.
3. Each plan has its own branch and worktree; every change lands through a pull request whose tests report as checks.
4. The skills (`efiongs-fomo-*`) say how a session refines, orchestrates and lands a plan; the agents do one step, scan, review or report.
5. A project describes itself in its own files; the package names no project.

## What the project supplies

* `AGENTS.md`: the Linear team key (and project label, if the team is shared), the branch and worktree scheme, the commit identity and trailers, the interpreter, the verification rules (tests, test levels, disposable test data, static checks), the system map and its check, and how a plan lands (submit command, approval, cleanup). `docs/templates/AGENTS.md` is a sample for a made-up project.
* `factory.toml`: the team key, in the file the tools read. `docs/templates/factory.toml` is a sample.
* In Linear: the statuses Backlog, Todo, Refined, In Progress, In Review, Done and Canceled, and the labels `refining`, `needs owner` and `escaped` (and the project label, if any). `check-setup` tells you what is missing:

```
python <efiongs-fomo-linear folder>/scripts/linear.py check-setup --team KEY [--label LABEL]
```

  It is read only: it checks that the login works, names what is missing and exits 1, and prints no secret.
* Its check commands (the ones `AGENTS.md` names), run by the project's own pull-request workflow.
* Its own model choice, if it wants one: add a `model` line to an installed agent file.

## What each machine supplies

* Logins: the Linear login (`LINEAR_API_KEY`, or `LINEAR_CLIENT_ID` and `LINEAR_CLIENT_SECRET`, in the environment or a file `SECRETS_FILES` names) and the GitHub access the project's landing needs. Never in a repository.
* Models: the harness's own choice, set in its settings or in an agent file.
* Tools: `git`, Python 3 for the clients, and the harness itself.

## Install the workflow

Draft: the plugin and package install is written with the packaging change. Until then, copy the folders of this repository at a tag (`vX.Y.Z`; the [tags](https://github.com/efi0ng/efiongs-fomo-agents/tags) list them) into the harness's own folders:

* `skills/*` into the harness's skills folder (`.claude/skills/`, `.opencode/skills/` or `.pi/skills/`), side by side: a skill names a sibling skill's files by the sibling's name.
* `agents/*.md` into its agents folder (`.claude/agents/`, `.opencode/agent/` or `.pi/agents/`). Each file is one agent, loaded by all three harnesses.

PI needs the `pi-subagents` extension and the project trusted (`/trust`). The Linear skill's optional PI extension, `efiongs-fomo-linear/pi-extension/deny-paths.ts`, is loaded by PI only if you register it.
