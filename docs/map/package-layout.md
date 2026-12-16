---
paths:
  - package.json
---
# Package layout

## What it is
What makes the repository one installable package for Claude Code, OpenCode and PI.

* `package.json`: the PI manifest. It lists each skill folder, the PI extension and the agents folder; a new skill is added here.
* `fomo fomo-agents check-package` (the suite's, the same code `fomo-agents` reads the package with; run by `check`): every agent file holds only the keys all harnesses load, and every bundled-file path in a skill or agent text resolves in the skills folder. An agent loads a skill by name and never names its folder.

## Runs on
The `check` workflow (its package check step). Placed into a project's `.fomo/` by `fomo-agents` ([efiongs-fomo](https://github.com/efi0ng/efiongs-fomo)).

## Used by
Every project that installs the package; a change to the manifest or to `skills/` or `agents/` needs a change file ([release](release.md)).

## Touches
[Release](release.md) (change files).

## Gotchas
* A key a harness does not know is ignored, so a wrong agent header fails in one harness without a word; the package check is the only guard.
* A skill's text names its own files relative to its folder and a sibling's by the sibling's name.

## Avoid
* A `model` key or a bash rule in an agent header: not every harness reads them.
* A skill folder named by a placeholder or a harness folder (`.claude/`, `.pi/`) in agent text.

## Removed
None known.

## Quality
Not assessed.
