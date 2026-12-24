---
paths:
  - skills/efiongs-fomo-linear/SKILL.md
---
# The Linear client

## What it is
The command-line client every session uses to read and change plans in Linear: the suite's Go tool `linear`, run as `.fomo-bin/fomo linear` (source and tests in `efiongs-fomo`, `cmd/linear`). The package holds only its callers.

* `linear` (the suite's tool, pinned in `skills/efiongs-fomo-map/scripts/tools-manifest.json`): GraphQL over HTTPS. The login is an app login (`LINEAR_CLIENT_ID`, `LINEAR_CLIENT_SECRET`) or a personal key (`LINEAR_API_KEY`), found in the environment, then the files `SECRETS_FILES` names, then the file `SETTINGS_FILE` names, then `.env`. `owner` is the user `LINEAR_OWNER` names. `--json` goes before the command. `LINEAR_API_URL` (environment only) points it at a test's own stand-in API; the package ships none.

## Runs on
Windows, Mac and Linux, with no Python (the launcher downloads the tool).

## Used by
The linear skill and every skill that reads or writes issues ([the skill](../../skills/efiongs-fomo-linear/SKILL.md)).

## Touches
Linear's API and the cached app token, outside the repository. The pin is on the [map launcher](map-launcher.md).

## Gotchas
* Every machine asks for the same app scopes: a different set replaces the app's tokens.
* The package's skills name the command the pinned suite has: a release that changes a skill's command ships with the pin that carries it.

## Avoid
* Printing, logging or committing a login value.
* A project's team, label or key in the client: the project's `factory.toml` and `AGENTS.md` carry them.

## Removed
* The PI deny-paths extension (`pi-extension/deny-paths.ts`), with PI as a harness (FOMO-348).

## Quality
Not assessed.
