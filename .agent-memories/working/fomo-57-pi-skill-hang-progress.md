# Progress: fomo-57-pi-skill-hang

Issue: FOMO-57 (PI agents get no Factory skills; pi -p waits for standard input)
Branch: `wip/fomo-57-pi-skill-hang`
Worktree: `../efiongs-fomo-agents-worktrees/fomo-57-pi-skill-hang` (beside the clone)

## 2026-12-13

* Orchestration started on a Linux CPU dev pod, mode `continue-and-record`, from `origin/main` at `83dcd75` (v0.1.0). Two steps: FOMO-60, FOMO-61.
* Decision: the pod's live checks run on the pod that runs this session (PI 1.9.0, `pi-subagents` 0.90.0, the subscription token-sharing login), so no second pod is rented; no spend beyond this pod.
* Decision: the checks the steps place on the owner's Windows PC (PI's own Codex login; the PowerShell and cmd forms through the installed `pi`) cannot run on a Linux pod. The PI subagent check runs here under provider `openai` with the token-sharing login; the Windows forms go to the owner as checks before approval.

### Step 1 (FOMO-60): stopped for the owner, commit `3263c97`

* Done:
  * All eight agents set `inheritSkills: true`; the layout test requires it on every agent; README, `docs/joining.md` and CONTRIBUTING say only `pi-subagents` reads it (CONTRIBUTING also marks `disallowedTools` Claude Code only).
  * The change file `changes/pi-subagents-inherit-skills.md` says PATCH.
* Verified:
  * Red then green: with the key removed from one agent, `test_agent_keys_are_the_shared_set[efiongs-fomo-map-steward]` failed; restored, `tests` gave 285 passed in 13.62 s. Both hook tests and `changecheck.py --base origin/main` clean.
  * OpenCode 2.4.5: `debug agents` lists eight; one turn's 13 request bodies at a local stub carry neither `inheritSkills` nor `disallowedTools` (the stub answered 500, so the turn did not finish).
  * Claude Code 2.1.337: `claude plugin validate` passed with eight agents and no warning about the key.
  * PI 1.9.0 against a scripted local stub, stdin closed: the impact scanner child's request lists 9 package skills (`efiongs-fomo-map` among them) on the branch and none on `main`.
* Tests: +0 -0 = net 0 (budget 1); the existing parametrised test gained one assert and one key.
* Not run: the live PI run returning a `map-check lookup` answer and the one Claude Code turn. The session has no model key (`models.json` refers to `OPENAI_API_KEY`, unset here) and the `claude` CLI is not logged in; a search for a key was refused by the session's permissions, rightly.
* Deviations: the PI and OpenCode runs used local stubs in place of the model. `pi-subagents` 0.90.0 finds a project-installed package's agents only in a trusted project (`--approve` for a `pi -p` run); without it the child lookup says "Unknown agent".
* For later steps: Step 2's pod check needs the same key; its guide note could also say that `pi -p` needs `--approve` for a project-local install.
