# Progress log: fomo-33-agents-repo

* Plan issue: FOMO-33 (the workflow package efiongs-fomo-agents: its own public repository, installed by any project)
* Branch: `wip/fomo-33-agents-repo` in `efi0ng/efiongs-fomo-agents`
* Worktree: `../efiongs-fomo-agents-worktrees/fomo-33-agents-repo` (beside the clone)

## 2026-12-12

* Orchestration started on a CPU dev pod. Mode: continue-and-record. 7 steps (FOMO-40 to FOMO-46), full shipping, spend cap $2 (Step 2's live check), owner check of both trees at Step 7.
* Source of the content: `efiongs-fomo` branch `wip/fomo-33-workflow-package` at `0d485c0`.

### Step 1 (FOMO-40): done, commit `65bb223`

* Done:
  * The package is at the repository root: `skills/` (10 `efiongs-fomo-*`, the PM marked optional), `agents/` (8, one file each, shared key set, the four read-only ones `edit: deny` plus `disallowedTools: Edit, Write`), `docs/joining.md` (install section a placeholder for Step 2), `docs/templates/`, `tests/`, `changes/fomo-33-agents-repo.md` (MINOR). Copied from `0d485c0` in `81ebd7d`; clean-keeping files in `e4bcf32`.
  * `check` (pytest, hook tests, secret and denylist scans, change-file rule in `.github/scripts/changecheck.py`) passes on draft PR #1 at `65bb223`.
* Verified:
  * `pytest -q tests`: 276 passed in 12.89 s; both hook shell tests pass.
  * Red by mutation: the change-file rule broken (`if False:`) fails `test_change_file_rule` (1 failed, 5 passed); `model: x` in an agent fails its key-set case.
  * Done-when greps (private terms, old home, `.pyc`, agent `tools`/`model`/bash) print nothing; header test collects 10 skills and 8 agents.
* Tests: +2 -1 = net +1 (budget about 3).
* Deviations:
  * `main` had no LICENSE; an MIT LICENSE identical to efiongs-fomo's was added.
  * Hook tests are in `tests/hooks/`, not beside the hooks: `hooks_test.sh` copies `.githooks/*` wholesale.
  * `docs/joining.md`: the old Skillshare and adapter install sections were replaced by a short draft note now, not in Step 2.
  * `pm-check.ps1`: `-Client` is required with `-Team` (its default was a `../..` path).
* For later steps:
  * The change-file rule already counts `.claude-plugin/` and `package.json` as manifests (Step 2).
  * Step 2 confirms whether Claude Code takes `disallowedTools`.

### Step 2 (FOMO-41): partial, waits on the owner, head `e118118`

* Done:
  * `0c3d36a`: the `fomo` Claude Code plugin is `.claude-plugin/marketplace.json` alone (`strict: false`, 9 skills and 8 agents listed in the entry); the `fomo` PI package is `package.json` (`pi` key: 9 skills, `subagents.agents: ["./agents"]`, the `deny-paths.ts` extension).
  * `e118118`: `docs/joining.md` install section, harness by harness, and the read-only agents paragraph.
* Verified:
  * `tests/test_manifests.py`: green; red with an agent or a skill removed, the PM added, or the extension removed. Package pytest 277 passed in 12 s. `check` passed at `e118118`.
  * Clean installs, empty git project, throwaway HOME, no GitHub credential, `GIT_TERMINAL_PROMPT=0`, at the plan branch:
    * Claude Code 2.1.337: `claude plugin validate .` passed; `claude plugin marketplace add efi0ng/efiongs-fomo-agents#wip/fomo-33-agents-repo`, `claude plugin install fomo@fomo`; `plugin details` and the init event list 9 skills and 8 agents as `fomo:efiongs-fomo-*`; no warning on `disallowedTools` at load.
    * PI 1.9.0 with pi-subagents 0.90.0: `pi install git:github.com/efi0ng/efiongs-fomo-agents@wip/fomo-33-agents-repo -l`; `get_commands` lists 9 `skill:efiongs-fomo-*`; `/subagents-doctor`: package agents 8. Extension load not confirmed (no error).
    * OpenCode 2.4.5 by copy (10 skills into `.opencode/skills/`, 8 agents into `.opencode/agent/`): `opencode debug agents` lists 8 subagents.
    * Skillshare 0.38.2, plain folders: 10 skills synced, named `skills__*`; `agents/` refused ("reserved name"). Not documented; the owner's own layout question.
  * Live check: OpenCode only (free model `opencode/deepseek-v4.1-flash-free`, $0): the report writer loaded `efiongs-fomo-map`, folder `<project>/.opencode/skills/efiongs-fomo-map`, and printed `v0.20261212.0`.
* Not done: the Claude Code and PI live checks. Neither has a model login on this pod: a nested `claude` says `loggedIn: false` (this session's login is not on disk); PI's provider needs `OPENAI_API_KEY`, unset. Claim 5 (`disallowedTools` taken at run time) is shown only at load.
* Spend: $0.00 of the $2 cap; no paid run made or failed.
* Tests: +1 -0 = net 1 (budget about 1).
* Deviations:
  * No `plugin.json`: with one, Claude Code loads all of `skills/` (the PM included); with both and component lists it refuses "conflicting manifests". The marketplace entry carries the lists.
  * The step's last commit does not yet carry `Completes FOMO-41`.
* Run halted here for the owner (orchestration stops for an owner setup job).

### Step 2 (FOMO-41): Claude Code live check, remediation 1

* One nested `claude -p --model haiku --max-turns 4` with a throwaway config, the pod's subscription login and a clean plugin install at `fd0d7f0`, no GitHub credential. It ran with `--permission-mode bypassPermissions`, so `disallowedTools` was the only thing that could refuse an edit.
* `fomo:efiongs-fomo-quality-checker` loaded `efiongs-fomo-map` by name; folder `<config>/plugins/cache/fomo/fomo/<version>/skills/efiongs-fomo-map`; `scripts/tools.py --version` printed `v0.20261212.0`.
* `disallowedTools: Edit, Write` held: both tools absent from the subagent ("No such tool available"); no warning in stdout or stderr. The key stays.
* Usage: plan use (haiku, about 2,200 output tokens); $0 in dollars.
* Still open: the PI live check (no PI login on this pod); asked the owner where it runs.

### Step 2 (FOMO-41): done without the PI live check, head `88c8083`

* PI live check: not done. With the ChatGPT login on the pod, the package installed and a plain prompt and a shell call answered in seconds. Every run that loaded `efiongs-fomo-map` (by subagent, by name, by `/skill:`) hung with no output until its timeout and wrote no session file. Two earlier runs failed on the model instead: `gpt-5.4-mini` is not in a ChatGPT account's catalog, and `gpt-6.2-sol` refuses `--thinking minimal`.
* Owner, 12 December 2026: skip PI and file it as an issue to fix before the switch-over goes live. Filed FOMO-57.
* Spend for the step: $0 in dollars; plan use only.
* The executor made three remediation attempts (the Claude Code check, then PI twice); the orchestrator ran the PI diagnosis itself.

### Step 3 (FOMO-42): done, commit `80471ab`

* Done: `release.yml` and `.github/scripts/release.py`: a merge to `main` with `changes/*.md` raises the version by the largest bump, writes `CHANGELOG.md`, deletes the change files and pushes an annotated `vX.Y.Z` as the release App after the secret and denylist scans, in one atomic push. No GitHub Release. README has Install and Releases.
* Verified: `tests/test_release.py` 8 passed in 0.11 s; red by mutation for no change file (`if False:`) and for a string sort of tags. `release.yml` read against efiongs-fomo's: same App token, tag guard, scans and atomic push; no Go, publish job or dispatch. `check` green at `80471ab`.
* Tests: +5 -0 = net 5 (budget 4): the existing-tag refusal cannot be reached through `plan`, so it has its own test.
* Deviations: the existing-tag refusal is its own function (`ensure_unpublished`); the live guard is the workflow's `ls-remote` step, not run.
* For later steps: the tag `vX.Y.Z` is the only version; no manifest has a version field.

### Step 4 (FOMO-43): done in efiongs-fomo, PR #60 at `a7d29f9`

* Done: the Go tool `fomo-agents` (`install`, `check`) on `wip/fomo-43-agent-placer` (`323070e`, `a7d29f9`). It reads `[agents]` of `factory.toml`, clones the package anonymously at a `vX.Y.Z` tag (latest when none is named; `--ref` warns), places the 9 skills and 8 rendered agents for Claude Code, OpenCode and PI in the user's harness folders, sets each harness's default model, registers PI's deny-paths extension, and records what it placed in `~/.fomo-agents/placed.json` so a second install removes what the new package lacks. Layout comes from the package's `package.json`.
* Verified: `go vet` clean; `go test` of the new packages ok (no `-race` here: no C compiler); `check` green on PR #60, which is ready with auto-merge. Red by mutation for the tag check, the broken-settings refusal, a project write and a missing extension entry.
* Done-when run (throwaway HOME, `--ref wip/fomo-33-agents-repo`): the ref warning; 9 skills and 8 agents in each harness; the wrong Claude model warned; exit 0; the project's `git status --porcelain` empty before and after. On a stand-in bare repo: latest `v1.10.0` over `v1.9.0`; `v9.9.9`, `main` and a branch refused (exit 3). The clone's curl trace held no authorization line.
* Tests: +13 -0 = net 13 (budget about 8): each must-catch claim and each harness's rendering has its own test.
* Deviations: a settings file that does not parse makes `install` exit 3 after placing the rest (counted as a write failure). A PI `extensions` entry is not removed if a later package drops the extension.
* Not shown: OpenCode's user skills folder loading live (no OpenCode command lists skills); OpenCode and PI model lists in a home with no login.
* For later steps: harness paths: Claude `~/.claude/{skills,agents,settings.json}`; OpenCode `$XDG_CONFIG_HOME` or `~/.config`, then `opencode/{skills,agents,opencode.json}`; PI `~/.pi/agent/{skills,agents,settings.json}`, the extension at `~/.pi/agent/efiongs-fomo/deny-paths.ts`. Exit 3 is the tool's failure code.

### Step 5 (FOMO-44): done in efiongs-fomo, PR #61 at `b678a6e`

* Done: `30fae74` adds `harnesses = [...]` to `[agents]` (a harness outside it gets the package defaults, with a note); `b678a6e`: after set-up (and the harness update with `--latest`), `dev-pod up` reads `factory.toml` at the root of the first repo, and when it holds a real `[agents]` table (TOML-parsed) it fetches `fomo-agents` from its own suite release, checks its sha256 against the manifest, puts it on the pod and runs `fomo-agents install` as the work user. Its tag, warnings and notes reach `up`'s output; a non-zero exit fails `up` at set-up, scrubbed; a refused download or a `(devel)` suite warns and `up` goes on.
* Verified: `go vet` clean; `go test` of `internal/devpod`, `internal/agentconf`, `cmd/fomo-agents` ok; `check` passed at `b678a6e` (read with `gh` by the PM: the pod's anonymous API calls were used up). Red by mutation: a substring match for `[agents]` fails 4 cases (comment, string, multi-line string, similar table).
* Scratch-project run (throwaway HOME, `--ref` over a local clone: no suite release carries `fomo-agents` yet): 9 skills and 8 agents per harness, Claude model set, the PI extension placed; same as Step 4's run except an unlisted harness's models are dropped by design.
* Tests: +6 -0 = net 6 (budget about 5).
* Deviations:
  * `dev-pod` downloads and checks the binary itself, then uploads it over SSH, instead of the pod fetching it: same check, no pod tools needed; the caller needs GitHub access, not the pod.
  * `[agents] harnesses` added to `fomo-agents` (with its own change file).
  * The real download is shown only by the stand-in tests.
* For later steps: PR #61 is stacked on PR #60. The anonymous GitHub API allows 60 calls an hour from this pod: read checks with `gh` through the PM or sparingly.

### Step 6 (FOMO-45): done in efiongs-fomo, PR #62 at `674032f`

* Done: `origin/main` merged in (the FOMO-39 fix was already there); the hook and denylist tests moved from `test/` to `.github/scripts/hooks-test.sh` and `denylist-scan-test.sh`, with `check.yml` and `AGENTS.md` following; a root `.gitignore`; the README has a layout table naming every root entry and points to efiongs-fomo-agents for the workflow package. One private issue key in `AGENTS.md` replaced. Root now: `.gitattributes .githooks .github .gitignore AGENTS.md CONTRIBUTING.md LICENSE README.md changes cmd factory.toml go.mod go.sum images internal`.
* Verified: `check` passed on `674032f` (read with `gh` by the PM); PR #62 marked ready with auto-merge, stacked on PR #61. Locally `check.yml` calls the two new paths; the denylist test passes; the hooks test passes 15 of 15 with no global git config (2 checks fail when the machine's global config sets a denylist: filed FOMO-59). `git ls-files -i -c --exclude-standard` and the old-path grep print nothing.
* Tests: +0 -0 = net 0 (budget 0).
* Deviations: the hooks test is in `.github/scripts/`, not `.githooks/`, which it copies whole; the work is in two commits (`db16c46`, `674032f`), both with the closing trailer, after a stash split the staging.
* Filed: FOMO-58 (issue keys of the private project left in 9 efiongs-fomo files; a source change with change files), FOMO-59.

### Step 7 (FOMO-46): done

* Done: the private repository's frozen `linear-factory-*` copies (the PM included) now name this repository as their only source; its header test passes (53). The tidiness read of this repository changed nothing; three judgement calls went to the owner's check comment on the plan.
* Tests: +0 -0 = net 0 (budget 0). Deviations: none.
* All 7 steps done. Next: Shipping (branch challenger, closing commit, PR #1 ready).

## Closing

* Branch review: the plan challenger in branch mode, 7 points and 4 without evidence. Points 1, 5 and 7 (`fomo-agents`: read-only Claude agents could not load skills, a model once set stayed, the tag cache ignored the repository) went back as one fix in efiongs-fomo; the others go to the PR description.
* Lasting facts are kept in the plan's Linear issue. This log is deleted in the closing commit; git history keeps it.
