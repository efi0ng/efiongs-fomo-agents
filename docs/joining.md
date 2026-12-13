# Joining

A project adopts the model by placing the workflow package, nine skills and eight agents plus the optional PM skill, in its own git-ignored `.fomo/` folder with `fomo-agents`. Read the model and what you supply first, then install.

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
* Its own model choice, if it wants one: the `[agents]` table of `factory.toml` (below); the package's agent files name no model.

## What each machine supplies

* Logins: the Linear login (`LINEAR_API_KEY`, or `LINEAR_CLIENT_ID` and `LINEAR_CLIENT_SECRET`, in the environment or a file `SECRETS_FILES` names) and the GitHub access the project's landing needs. Never in a repository.
* Models: the harness's own default, unless the project's `[agents]` table names one (below).
* Tools: `git`, Python 3 for the clients, `fomo-agents` and the harness itself.

## Install the workflow

There is one route, the project's own `.fomo/` folder. `fomo-agents` places the package there, and `fomo-agents run` starts a session with it loaded. The details are in the [`fomo-agents` README](https://github.com/efi0ng/efiongs-fomo/blob/main/cmd/fomo-agents/README.md); this page gives the steps.

1. **Get `fomo-agents`.** It is not in this package: the README's [A fresh machine](https://github.com/efi0ng/efiongs-fomo/blob/main/cmd/fomo-agents/README.md#a-fresh-machine) says how to download it from a [suite release](https://github.com/efi0ng/efiongs-fomo/releases) and check it. A project that takes its tools from this package finds the suite it pins in `skills/efiongs-fomo-map/scripts/tools-manifest.json`.
2. **Name the package in `factory.toml`.** Only the `[agents]` table is read, and every key in it is optional; `docs/templates/factory.toml` has a commented sample:

```toml
[agents]
package = "^1.0.0"                 # a release or a range; absent: the latest release
optional = ["efiongs-fomo-pm"]     # the PM skill, which the package's own list leaves out
harnesses = ["claude", "opencode"] # the harnesses the project supports

[agents.claude]
model = "opus"                     # the orchestrator's model
[agents.claude.models]
efiongs-fomo-step-executor = "sonnet"   # agent name -> model
```

   This route (`install`, `run` and a `.fomo/` that Claude Code loads with `--plugin-dir`) needs `fomo-agents` 1.1.0 or later; ranges and `optional` need no more. The PM skill (`efiongs-fomo-pm`, which needs `herdr-desktop`) is in no install unless `optional` names it.
3. **Place it.** `fomo-agents install` puts the package in `.fomo/` at the project's git top level and keeps `.fomo/` out of git. Besides `.fomo/` it writes only the empty lock file `.fomo.lock` and the exclude lines that keep both out of git (the README's "Project mode" has the details), and nothing in your own harness settings.
4. **Track the pointer settings for OpenCode and PI.** Both find `.fomo/` through files the project tracks itself, which `install` never writes:

```
opencode.json           {"skills": ["./.fomo/skills"], "plugins": ["./.fomo/opencode/plugin"]}
.pi/settings.json       {"skills": ["../.fomo/skills"], "subagents": {"agentScanDirs": [".fomo/pi/agents"]},
                         "extensions": ["../.fomo/skills/efiongs-fomo-linear/pi-extension/deny-paths.ts"]}
```

   PI reads a project's settings only once the folder is trusted. Claude Code needs no tracked setting.
5. **Start sessions with `run`.** From the project, `fomo-agents run claude`, `fomo-agents run opencode` or `fomo-agents run pi` places `.fomo/` when it is missing, damaged, out of range, from an older layout or rendered from other `[agents]` choices (so an edited `factory.toml` makes the next `run` place it again), loads it and passes the orchestrator model from `[agents.<harness>] model`. Everything after `--` goes to the harness unchanged and wins over the model: `fomo-agents run claude -- --permission-mode plan`. OpenCode gets no `--model` from `run`: the placed plugin sets `[agents.opencode] model` on OpenCode's `build` and `plan` agents, so the interactive app has it too, and OpenCode's own default model is never set (a project whose own config sets `model`, or defines `build` or `plan`, keeps its own). OpenCode's built-in subagents `explore` and `general` run on OpenCode's default model unless `[agents.opencode.models]` names them. Claude Code is started as `claude --plugin-dir .fomo` (skills and agents are named `fomo:<name>`); `run` passes that for you and registers nothing in your Claude Code home.
6. **Check.** `fomo-agents check` names each missing pointer setting, any project skill or agent that shadows one in `.fomo/`, and a Claude Code plugin source left tracked by the old route (the README names the settings), which you should remove.

`install` moves to a newer release in range when you run it; `run` leaves a `.fomo/` that meets `package` and was rendered from the current `[agents]` choices as it is, so a new release never changes the tree under sessions already running. Run `install` where you choose to take a newer release.

A skill names its own files relative to its folder, and an agent loads a skill by name, never by path: the harness gives the skill's folder when the skill loads.

### PI notes

**Scripted runs (PI 1.9.0).** With non-terminal stdin, `pi -p` reads to EOF before its first request. If stdin stays open, PI waits without printing a result. When there is no input to send, use `pi -p ... </dev/null` in sh, `$null | pi -p ...` in PowerShell, or `pi -p ... < NUL` in cmd. Terminal stdin needs no redirection. If the run needs project-local agents or skills, use `--approve` only if you trust the checkout and haven't already approved it.

**ChatGPT logins (PI 1.9.0).** The Codex option in `/login` uses `openai-codex` on the ChatGPT backend. Sign in with ChatGPT token sharing uses the built-in `openai` provider with the access token as its API key. Keep the base URL exactly `https://api.openai.com/v1`, with no trailing slash. Only with that provider, URL and token does PI automatically omit the fields this route rejects: `max_output_tokens`, `temperature`, `prompt_cache_retention` and `prompt_cache_options`. PI still sends `service_tier` and any `samplingParams` (such as `top_p`) if configured. Set neither, and do not point a differently named provider at that URL in `models.json`.

### Read-only agents

The impact scanner, the plan challenger, the quality checker and the quality engineer change nothing. Outside a pod, their own text, `edit: deny` and, in Claude Code, `disallowedTools` hold them. On a pod, Claude Code and OpenCode also forbid their edits by the pod's settings, and only OpenCode limits their shell commands: Claude Code cannot limit an agent's shell commands, and PI has no shell limit.
