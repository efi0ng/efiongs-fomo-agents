MINOR

* `skills/efiongs-fomo-map/scripts/tools.py`, the Python form of the launcher, is gone. Run a tool with `.fomo-bin/fomo <tool> ...`, which `fomo-agents install` places; a checkout that has no launcher runs the published first-download script (`docs/joining.md`, "Get the launcher"). A project's own script or hook that still calls `tools.py` has to move to the launcher before it installs this release. `tools-manifest.json` stays where it was.
* The joining guide's one-line first download is replaced by that script, saved to a file and then run.
* The joining guide and the sample `factory.toml` say how a project turns on the Factory's git hooks: a `[hooks]` table, then `.fomo-bin/fomo hooks on`.
