# Joining

A project adopts the model by placing the workflow package, nine skills and nine agents plus the optional PM skill, in its own git-ignored `.fomo/` folder with `fomo-agents`. Read the model and what you supply first, then install.

This page is for a project. To give one more computer the settings, secrets and server logins of a Factory that already runs, follow [Add another computer](another-computer.md).

Last tried on 2026-12-29 in a fresh Linux container (Debian 12, x86-64), with no login, up to `plan new`. On a Mac, only the first download (step 1) was run, on 2027-01-01. The other lines for a Mac, and those for Windows, are not tried; each is marked so.

## The model in five lines

1. A person agrees a plan with an agent; agents build it, test it and submit it as a pull request; the person approves.
2. Plans, steps and their status live in the issue tracker (Linear), not in the repository.
3. Each plan has its own branch and worktree; every change lands through a pull request whose tests report as checks.
4. The skills (`efiongs-fomo-*`) say how a session refines, orchestrates and lands a plan; the agents do one step, scan, review or report.
5. A project describes itself in its own files; the package names no project.

## What the project supplies

* `AGENTS.md`: the Linear team key (and project label, if the team is shared), the branch and worktree scheme, the commit identity and trailers, the interpreter, the verification rules (tests, test levels, disposable test data, static checks), the system map and its check, and how a plan lands (submit command, approval, cleanup). `docs/templates/AGENTS.md` is a sample for a made-up project.
* A pointer file in the worktrees folder: a worktree beside the main checkout does not inherit the project's `AGENTS.md` by directory ancestry, so the pointer leads an agent there. Keep it.
* `factory.toml`: the team key and the `[plan]` table, in the file the tools read. `docs/templates/factory.toml` is a sample. Without `[plan]`, `plan new`, `plan submit` and the Monitor refuse the project. Its two required keys:

```toml
linear_team = "SMP"

[plan]
worktrees = "../pebble-worktrees"  # one folder per plan is made in here; relative to the main checkout
base = "main"                      # the branch a plan starts from and lands on
```

* A GitHub repository as the clone's `origin`, with the base branch pushed: `plan new` fetches that branch and starts from it.
* In Linear: the statuses Backlog, Todo, Refined, In Progress, In Review, Done and Canceled, and the labels `refining`, `needs owner` and `escaped` (and the project label, if any). `check-setup` tells you what is missing:

```
.fomo-bin/fomo linear check-setup --team KEY [--label LABEL]
```

  It is read only: it checks that the login works, names what is missing and exits 1, and prints no secret.
* Its check commands (the ones `AGENTS.md` names), run by the project's own pull-request workflow.
* Its own model choice, if it wants one: the `[agents]` table of `factory.toml` (below); the package's agent files name no model.

## What each machine supplies

* A supported system: Linux x86-64, Windows x86-64 or macOS arm64.
* First, before anything is installed: `curl`, CA certificates, `git` and, on Linux and a Mac, `awk` and `sha256sum` or `shasum` (most systems have these two). On Debian or Ubuntu, as root:

```sh
apt-get update && apt-get install -y curl ca-certificates git ripgrep fd-find
ln -s "$(command -v fdfind)" /usr/local/bin/fd   # Debian and Ubuntu name fd "fdfind"
```

* A git identity, which nothing here sets; without one the first commit stops:

```sh
git config --global user.name "Your Name"
git config --global user.email "you@users.noreply.github.com"
```

* A harness on the path: [Claude Code](https://code.claude.com/docs/en/setup) or [OpenCode](https://opencode.ai/docs/) 2, signed in. Installing the package needs none; starting a session does. Claude Code's own installer puts it in `~/.local/bin`, which a fresh Linux machine may not have on its path.
* Logins, never in a repository: the Linear login (`LINEAR_API_KEY`, or `LINEAR_CLIENT_ID` and `LINEAR_CLIENT_SECRET`) and, for `plan submit` and a worktree's push, the GitHub App's `GITHUB_AGENT_CLIENT_ID`, `GITHUB_AGENT_APP_KEY_FILE` and `GITHUB_OWNER_LOGIN`. `plan new` needs neither, only git's own access to `origin`. Each key is looked up in four places, and a later one wins:
  1. the Factory's secrets folder, for every project on the machine: `settings.env` and `secrets.env`, then `secrets.<name>.env` and `settings.<name>.env` where `FOMO_IDENTITY=<name>` is set. The folder is `~/.config/efiongs-fomo/secrets` on Linux, `%LOCALAPPDATA%\efiongs-fomo\secrets` on Windows and `~/Library/Application Support/efiongs-fomo/secrets` on a Mac (the last two not tried);
  2. `.env` in the checkout, which the project's `.gitignore` must name;
  3. the files `SETTINGS_FILE` names, then the files `SECRETS_FILES` names (each set in the environment or in that `.env`; several paths are separated by `;`);
  4. the environment.
* Models: the harness's own default, unless the project's `[agents]` table names one (below).
* Tools: `rg` and `fd`; for the hooks, git 2.36 or newer and [gitleaks](https://github.com/gitleaks/gitleaks/releases) 8.30.1 or newer on the path (from its releases page: a distribution's own package can be older or missing). Sessions search with `rg` and `fd`, with bounded output, and never read a large file whole.

## Install the workflow

There is one route, the project's own `.fomo/` folder. `fomo-agents` places the package there, and `fomo-agents run` starts a session with it loaded. Nothing goes on your path: after step 1, type `.fomo-bin/fomo fomo-agents ...` from the project's git top level wherever this page says `fomo-agents ...`. The details are in the [`fomo-agents` README](https://github.com/efi0ng/efiongs-fomo/blob/main/cmd/fomo-agents/README.md); this page gives the steps.

1. **Get the launcher (a clone with no `.fomo-bin/fomo`).** From the project's git top level, with its `factory.toml` in place (above, and step 2), run the first-download script that every [suite release](https://github.com/efi0ng/efiongs-fomo/releases) publishes. The commands below save it in the temporary folder, run it only when the download worked, and delete it. It fetches `fomo` of the newest release for the machine, refuses it unless its sha256 is the one in that release's `manifest.json`, and runs `fomo fomo-agents install`, which places `.fomo/` and `.fomo-bin/fomo` (step 3). Downloads are kept for the next project in the Factory's cache folder, which is safe to delete: `~/.cache/efiongs-fomo` on Linux, `%LOCALAPPDATA%\efiongs-fomo\cache` on Windows and `~/Library/Caches/efiongs-fomo` on a Mac (the last two not tried). A project keeps no copy of the script, and nothing else of the project downloads a Factory tool.

   `sh` (Linux x86-64; macOS arm64, run on 2027-01-01; Git Bash on Windows, not tried; needs `curl`, `awk` and `sha256sum` or `shasum`):

```sh
f=$(mktemp) && curl -fsSL https://github.com/efi0ng/efiongs-fomo/releases/latest/download/first-download.sh -o "$f" && sh "$f" && rm "$f"
```

   PowerShell (Windows x86-64, not tried):

```powershell
$f = Join-Path ([IO.Path]::GetTempPath()) "first-download-$PID.ps1"
Invoke-WebRequest -UseBasicParsing https://github.com/efi0ng/efiongs-fomo/releases/latest/download/first-download.ps1 -OutFile $f; if ($?) { powershell -NoProfile -ExecutionPolicy Bypass -File $f; Remove-Item $f }
```

   A checkout that has `.fomo-bin/fomo` runs `.fomo-bin/fomo <tool> ...` for every Factory tool and needs no script. To download a tool by hand, see the `fomo-agents` README's [A fresh machine](https://github.com/efi0ng/efiongs-fomo/blob/main/cmd/fomo-agents/README.md#a-fresh-machine). A project that takes its tools from this package finds the suite it pins in `skills/efiongs-fomo-map/scripts/tools-manifest.json`.
2. **Name the package in `factory.toml`.** `fomo-agents` reads only the `[agents]` table, and every key in it is optional; `docs/templates/factory.toml` has a commented sample:

```toml
[agents]
package = "^5.1.10"                # a release or a range; absent: the latest release
optional = ["efiongs-fomo-pm"]     # the PM skill, which the package's own list leaves out
harnesses = ["claude", "opencode"] # the harnesses the project supports

[agents.claude]
model = "opus"                     # the orchestrator's model
[agents.claude.models]
efiongs-fomo-step-executor = "sonnet"   # agent name -> model
```

   The script in step 1 brings a `fomo-agents` that knows all of this. The PM skill (`efiongs-fomo-pm`, which needs `herdr-desktop`) is in no install unless `optional` names it.
3. **Place it.** `fomo-agents install` (or the script in step 1) puts the package in `.fomo/` at the project's git top level, puts the launcher at `.fomo-bin/fomo` (`fomo.exe` on Windows) and keeps both out of git. Besides them it writes only the empty lock file `.fomo.lock` and the exclude lines that keep all three out of git (the README's "Project mode" has the details), and nothing in your own harness settings.
4. **Track the pointer setting for OpenCode.** OpenCode finds `.fomo/` through a file the project tracks itself, which `install` never writes:

```
opencode.json           {"skills": ["./.fomo/skills"], "plugins": ["./.fomo/opencode/plugin"]}
```

   Claude Code needs no tracked setting.
5. **Start sessions with `run`.** From the project, `fomo-agents run claude` or `fomo-agents run opencode` places `.fomo/` when it is missing, damaged, out of range, from an older layout or rendered from other `[agents]` choices (so an edited `factory.toml` makes the next `run` place it again), loads it and passes the orchestrator model from `[agents.<harness>] model`. Everything after `--` goes to the harness unchanged and wins over the model: `fomo-agents run claude -- --permission-mode plan`. OpenCode gets no `--model` from `run`: the placed plugin sets `[agents.opencode] model` on OpenCode's `build` and `plan` agents, so the interactive app has it too, and OpenCode's own default model is never set (a project whose own config sets `model`, or defines `build` or `plan`, keeps its own). OpenCode's built-in subagents `explore` and `general` run on OpenCode's default model unless `[agents.opencode.models]` names them. Claude Code is started as `claude --plugin-dir .fomo` (skills and agents are named `fomo:<name>`); `run` passes that for you and registers nothing in your Claude Code home.
6. **Turn the git hooks on.** The Factory scans for secrets at every commit and push, and places `.fomo/` again after a checkout or a merge. A project asks for that with a `[hooks]` table in `factory.toml`, beside `[agents]` (an empty one is enough), and copies no hook file:

```toml
[hooks]
private_terms = false              # true: refuse a term of the private list that `git config aft.denylist <path>` names
noreply_identity = false           # true: refuse an author or committer address outside users.noreply.github.com
```

   Then, with gitleaks on the path, run `.fomo-bin/fomo hooks on` once in each clone; its worktrees share the hooks. `plan new`, `dev-pod up` and `dev-pod target setup` run it for a project with `[hooks]`. A clone that has `core.hooksPath` set runs `git config --unset core.hooksPath` first. The project's own steps at a commit or a push go in the same table; the [hooks README](https://github.com/efi0ng/efiongs-fomo/blob/main/cmd/hooks/README.md) has them.
7. **Check.** `fomo-agents check` names each missing pointer setting, any project skill or agent that shadows one in `.fomo/`, and a Claude Code plugin source left tracked by the old route (the README names the settings), which you should remove.
8. **Start a plan.** Commit `factory.toml`, `AGENTS.md` and `opencode.json` and push them to the base branch, then:

```
.fomo-bin/fomo plan new smp-1-first-note
```

   It makes the worktree `<worktrees>/smp-1-first-note` on the branch `wip/smp-1-first-note` and prints its path. The name is the plan's slug: team key, issue number, a few words.
9. **Add the project to the Monitor (optional).** The Factory Monitor is one window per machine for all its projects, on Windows and a Mac; Linux has no window and runs only its check. List each project in `monitor.toml`, which you write yourself, in `~/.config/efiongs-fomo/monitor/` on Linux, `%APPDATA%\efiongs-fomo\monitor\` on Windows or `~/Library/Application Support/efiongs-fomo/monitor/` on a Mac (the last two not tried):

```toml
[[project]]
name = "Pebble"
repository = "sample-owner/pebble"  # owner/name on GitHub
checkout = "~/pebble"               # the main checkout, which holds factory.toml
landing = false                     # true: the project lands through the Factory's own landing
```

   `.fomo-bin/fomo monitor check` names every mistake in the file and writes nothing. `.fomo-bin/fomo monitor install` installs and starts the window (Windows and a Mac, not tried).

`install` moves to a newer release in range when you run it; `run` leaves a `.fomo/` that meets `package` and was rendered from the current `[agents]` choices as it is, so a new release never changes the tree under sessions already running. Run `install` where you choose to take a newer release.

A skill names its own files relative to its folder, and an agent loads a skill by name, never by path: the harness gives the skill's folder when the skill loads.

### Read-only agents

The impact scanner, the plan challenger, the quality checker, the quality engineer and the fact-checker change nothing. Outside a pod, their own text, `edit: deny` and, in Claude Code, `disallowedTools` hold them. On a pod, Claude Code and OpenCode also forbid their edits by the pod's settings, and only OpenCode limits their shell commands: Claude Code cannot limit an agent's shell commands.
