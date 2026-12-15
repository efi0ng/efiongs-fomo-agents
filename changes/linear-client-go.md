MAJOR
The Linear client is now the Factory's Go tool: every skill, template and guide runs `.fomo-bin/fomo linear [--json] <command>` from the project or worktree root, with the same commands, options, text output, `--json` data and exit codes as before. `skills/efiongs-fomo-linear/scripts/linear.py` and `linear_stand_in.py` are gone, with their tests (the Go tool carries its own); Python is no longer needed for the Linear client. The skill's "From Python" import section is replaced by "From a script", which runs `--json list --team KEY --open --full [--all-pages] [--label NAME]...`.

To install: the project's tools pin must name a suite release that has `linear` (this release carries the pin of suite v0.20261215.6); a project on `^1` keeps the Python client until it moves. Change any caller of `python <folder>/scripts/linear.py` to `.fomo-bin/fomo linear`.

`skills/efiongs-fomo-pm/scripts/pm-check.ps1`: the `-Python` and `-Client` options are removed; the script runs the client as the checkout's `.fomo-bin/fomo linear` (`-Checkout` names the checkout). Drop both options from a project's allow rule or saved command.
