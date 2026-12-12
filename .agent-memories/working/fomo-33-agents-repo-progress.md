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
