PATCH
The PM skill starts every orchestration tab (Claude Code, PI, OpenCode) through `fomo-agents run <harness> -- <flags>`, so the session loads the project's `.fomo/`; a project whose card names its own wrapper for `fomo-agents` uses that command instead.
