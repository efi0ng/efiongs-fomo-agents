PATCH

The package's tools pin moves from suite v0.20261213.4 to v0.20261214.3 (`tools.py pin`): cistore 0.5.0 to 0.6.0 and fomo-agents 1.1.0 to 1.2.0; dev-pod, job-runner, map-check, needs-you, pod-check, pod-pool, review and soak-check are unchanged.

Changes to know, from the suite's changelogs:
* cistore 0.6.0: `cistore report FILE --token-file F` sends a report straight to the broker named in F with that token (a report-only token will do), as `progress --token-file` does: no session and no tailnet join. `report` now exits as `progress` does: 0 sent, 1 try again, 3 refused for good; a file that is not a report was exit 1 and is now 3.
* fomo-agents 1.2.0: where PI is signed in with a ChatGPT login only (`openai-codex`, no `openai`), `install` and `run pi` give PI `openai-codex/<id>` for each `openai/<id>` in `factory.toml`. The placed layout is now 3, so the first `run` or `install` after upgrading places `.fomo/` again.
* fomo-agents 1.1.1 and 1.1.2: Python bytecode beside the placed scripts no longer makes `.fomo/` be placed again; the model check warns, rather than failing, when a harness has no login for a model's provider.
