---
paths:
  - skills/efiongs-fomo-pages/scripts
---
# The pages client

## What it is
`scripts/pages.py` publishes an HTML or Markdown page to a project's pages repository and prints its link; standard library and `git` only.

* `publish`, `remove` and `list` work on `<ISSUE>/<NAME>.html|.md`, under a folder named for the issue key's team.
* Settings come from `efiongs-fomo-pages.toml` in the working folder or above it: `team`, `repository`, `base` and an optional `credential_helper`.
* Exit codes: 1 a bad request, 3 nothing published or changed.

## Runs on
Any machine with Python 3 and `git`.

## Used by
The pages skill ([the skill](../../skills/efiongs-fomo-pages/SKILL.md)).

## Touches
The project's pages repository, by a shallow clone and a push, retried when the push is refused.

## Gotchas
* No `GIT_*` variable passes to `git`, and the credential helper is the settings file's alone, so the PC's own login never pushes.
* Output never carries a credential: addresses and tokens are scrubbed.
* A name is refused if Windows could not hold it (device names, a trailing dot), on every system.

## Avoid
* A page name or settings value that leaves its folder.

## Removed
None known.

## Quality
Not assessed.
