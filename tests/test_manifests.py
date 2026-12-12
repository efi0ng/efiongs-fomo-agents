"""The Claude Code plugin and the PI package list every skill but the PM and every agent, and name files that exist.

A skill or agent left out of a manifest installs without a word: the harness just lacks it.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPTIONAL = {"efiongs-fomo-pm"}  # needs herdr-desktop, so no manifest lists it
SKILLS = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and p.name not in OPTIONAL)
AGENTS = sorted(p.name for p in (ROOT / "agents").glob("*.md"))
EXTENSION = "skills/efiongs-fomo-linear/pi-extension/deny-paths.ts"


def listed(paths):
    return sorted(Path(p).as_posix().removeprefix("./") for p in paths)


def test_plugin_and_pi_package_list_every_skill_but_the_pm_and_every_agent():
    # No plugin.json: a plugin that has one also loads the whole skills/ folder, the PM included.
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    assert not (ROOT / ".claude-plugin/plugin.json").exists()
    plugin = market["plugins"][0]
    pi = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["pi"]

    assert plugin["source"] == "./" and plugin["name"] == "fomo" and plugin["strict"] is False
    assert listed(plugin["skills"]) == [f"skills/{s}" for s in SKILLS]
    assert listed(plugin["agents"]) == [f"agents/{a}" for a in AGENTS]
    assert listed(pi["skills"]) == [f"skills/{s}" for s in SKILLS]
    assert pi["subagents"]["agents"] == ["./agents"]
    assert listed(pi["extensions"]) == [EXTENSION]
    for path in listed(plugin["skills"] + plugin["agents"] + pi["skills"] + pi["extensions"]):
        assert (ROOT / path).exists(), path
    assert all((ROOT / "skills" / s / "SKILL.md").is_file() for s in SKILLS)
