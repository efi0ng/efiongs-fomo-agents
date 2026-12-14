---
paths:
  - skills/efiongs-fomo-linear/scripts
  - skills/efiongs-fomo-linear/pi-extension
---
# The Linear client

## What it is
The command-line client every session uses to read and change plans in Linear; standard library only.

* `scripts/linear.py`: the client (GraphQL over HTTPS). The login is an app login (`LINEAR_CLIENT_ID`, `LINEAR_CLIENT_SECRET`) or a personal key (`LINEAR_API_KEY`), found in the environment, then the files `SECRETS_FILES` names, then the file `SETTINGS_FILE` names, then `.env`. `owner` is the user `LINEAR_OWNER` names.
* `scripts/linear_stand_in.py`: a stand-in for the API for trials; `LINEAR_API_URL` points the client at it. It answers only the operations the client sends.
* `pi-extension/deny-paths.ts`: a PI extension that blocks the file tools on the paths a project lists; a backstop, not a wall.

## Runs on
Any machine with Python 3; the stand-in on loopback.

## Used by
The linear skill and every skill that reads or writes issues ([the skill](../../skills/efiongs-fomo-linear/SKILL.md)).

## Touches
Linear's API and the cached app token, outside the repository. [Package layout](package-layout.md) (the extension is in `package.json`).

## Gotchas
* Every machine asks for the same app scopes: a different set replaces the app's tokens.
* The stand-in answers "not supported" for an operation it does not model, never an empty success.

## Avoid
* Printing, logging or committing a login value.
* A project's team, label or key in the client: the project's `factory.toml` and `AGENTS.md` carry them.

## Removed
None known.

## Quality
Not assessed.
