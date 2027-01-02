---
paths:
  - package.json
  - go.mod
  - skills/efiongs-fomo-quality/references/findings.md
  - tests/pkgtests/reports_test.go
  - tests/pkgtests/kernel_test.go
---
# Package layout

## What it is
What makes the repository one installable package for Claude Code and OpenCode.

* `package.json`: the manifest `fomo-agents` reads. Its `fomo` key lists each skill folder and the agents folder, shaped `{"skills": [...], "agents": [...]}`; a new skill is added here.
* `fomo fomo-agents check-package` (the suite's, the same code `fomo-agents` reads the package with; run by `check`): every agent file holds only the keys all harnesses load, every bundled-file path in a skill or agent text resolves in the skills folder, and no agent names a skill's own folder.
* Agents load a skill by name. Their text names `.fomo/skills/` for a skill file they open without loading the skill.
* `tests/pkgtests` (run by `go test ./...` in `check`; the root `go.mod` is a test-only module that ships no code): the package's content tests, changed in the same pull request as the files they guard. The plan and PR report templates keep their sections in order and stay self-contained; the quality kernel's body stays within its word limit; the `fetch-fomo.sh` tests are on the [map launcher](map-launcher.md).

## Runs on
The `check` workflow (its package check step). Placed into a project's `.fomo/` by `fomo-agents` ([efiongs-fomo](https://github.com/efi0ng/efiongs-fomo)).

## Used by
Every project that installs the package; a change to the manifest or to `skills/` or `agents/` needs a change file ([release](release.md)).

## Touches
[Release](release.md) (change files).

## Gotchas
* The review prompts of `efiongs-fomo` and of another repository read [the findings guide](../../skills/efiongs-fomo-quality/references/findings.md) by its address on this repository's `main`: moving or renaming it breaks them.
* An agent told only a skill file's name, not that it is in `.fomo/skills/`, searches the whole disk for it.
* A key a harness does not know is ignored, so a wrong agent header fails in one harness without a word; the package check is the only guard.
* A skill's text names its own files relative to its folder and a sibling's by the sibling's name.
* Trial a skill headless with `claude -p --permission-mode plan --output-format json`, in a `git archive` export of the base commit that holds no `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.opencode/`, `.fomo/`, memories or logs. Add `--strict-mcp-config --disable-slash-commands --setting-sources project`, a read-only tool list, `--no-session-persistence` and `--max-budget-usd`, or each run loads the whole local setup; read `total_cost_usd` for the spend. Give the trial only the work text as it stood at its first commit; put the step's diff and file list in the export or the prompt (the checker has no git); after a fix, re-run only the scenarios that went wrong.

## Avoid
* A `model` key or a bash rule in an agent header: not every harness reads them.
* A skill folder named by a placeholder or a harness folder (`.claude/`, `.opencode/`) in agent text.

## Removed
* PI as a harness (FOMO-348): the manifest's `pi` key, the PI extension and the agents' `inheritSkills`.

## Quality
Not assessed.
