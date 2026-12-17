PATCH

`efiongs-fomo-pm` starts every tab, not only orchestration tabs, with `fomo-agents run <harness> --`, keeping the `--` when no flags follow (Herdr appends the task, which the launcher refuses before `--`), and reads the new tab once to catch a failed start. The OpenCode argv gains its `--`.
