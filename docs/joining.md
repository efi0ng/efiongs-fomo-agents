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

Install at a release tag (`vX.Y.Z`; the [tags](https://github.com/efi0ng/efiongs-fomo-agents/tags) list them) so a project upgrades when it chooses. The package has ten skills and eight agents; the project-manager skill (`efiongs-fomo-pm`, which needs `herdr-desktop`) is optional and in neither the plugin nor the PI package: copy its folder from `skills/` if you want it.

A skill names its own files relative to its folder, and an agent loads a skill by name, never by path: the harness gives the skill's folder when the skill loads.

### Claude Code: the `fomo` plugin

```
claude plugin marketplace add efi0ng/efiongs-fomo-agents#vX.Y.Z
claude plugin install fomo@fomo
```

The `#vX.Y.Z` pins the marketplace to the tag; without it the default branch is followed. Add `--scope project` to the install to share it through the project's settings. The plugin loads nine skills and eight agents, all named `fomo:<name>` (a skill's text that starts a subagent names it plainly; the plugin prefixes it).

### PI: the `fomo` package

```
pi install npm:pi-subagents
pi install git:github.com/efi0ng/efiongs-fomo-agents@vX.Y.Z -l
```

The first line is the subagent extension the agents need; `-l` installs the package for the project only. Trust the project (`/trust`) so PI loads project packages. The package loads nine skills, eight agents and the Linear skill's `deny-paths.ts` extension, which refuses reads of secret paths (PI has no deny setting of its own).

**Scripted runs (PI 1.9.0).** With non-terminal stdin, `pi -p` reads to EOF before its first request. If stdin stays open, PI waits without printing a result. When there is no input to send, use `pi -p ... </dev/null` in sh, `$null | pi -p ...` in PowerShell, or `pi -p ... < NUL` in cmd. Terminal stdin needs no redirection. If the run needs project-local agents or skills, use `--approve` only if you trust the checkout and haven't already approved it.

**ChatGPT logins (PI 1.9.0).** The Codex option in `/login` uses `openai-codex` on the ChatGPT backend. Sign in with ChatGPT token sharing uses the built-in `openai` provider with the access token as its API key. Keep the base URL exactly `https://api.openai.com/v1`, with no trailing slash. Only with that provider, URL and token does PI automatically omit the fields this route rejects: `max_output_tokens`, `temperature`, `prompt_cache_retention` and `prompt_cache_options`. PI still sends `service_tier` and any `samplingParams` (such as `top_p`) if configured. Set neither, and do not point a differently named provider at that URL in `models.json`.

### OpenCode, or any harness: copy

```
git clone --depth 1 --branch vX.Y.Z https://github.com/efi0ng/efiongs-fomo-agents.git
```

Copy the folders of `skills/` side by side into the harness's skills folder (`.opencode/skills/`, `.claude/skills/` or `.pi/skills/`), and the files of `agents/` into its agents folder (`.opencode/agent/`, `.claude/agents/` or `.pi/agents/`). A skill names a sibling skill's files by the sibling's name, so keep them together. Each agent file is one agent that all three harnesses load. `pi-subagents` reads `inheritSkills: true` to give children PI's skills. OpenCode loopback requests exclude the key. Claude Code plugin validation passes with it; a live Claude Code turn is still an owner PR check. A copy has all ten skills and eight agents.

### Read-only agents

The impact scanner, the plan challenger, the quality checker and the quality engineer change nothing. Outside a pod, their own text, `edit: deny` and, in Claude Code, `disallowedTools` hold them. On a pod, Claude Code and OpenCode also forbid their edits by the pod's settings, and only OpenCode limits their shell commands: Claude Code cannot limit an agent's shell commands, and PI has no shell limit.
