MINOR

Agents act on, report and file only the findings that matter. One guide, `skills/efiongs-fomo-quality/references/findings.md`, holds the impact and likelihood scales, what passes, the proof rules and the `Finding:` line. They replace the old rule for small faults: no agent files an issue for an incidental finding on its own.

A new read-only agent, `efiongs-fomo-fact-checker`, checks the proof of a session's own findings. Add its two model lines to your project's own `factory.toml`, else it runs on each harness's default model:

```toml
[agents.claude.models]
efiongs-fomo-fact-checker = "haiku"

[agents.opencode.models]
efiongs-fomo-fact-checker = "openai/gpt-6-luna"
```
