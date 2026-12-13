"""The PI package manifest lists every skill but the PM and every agent, and names files that exist.

`fomo-agents` reads `package.json` as its list of what to place; a skill or agent left out installs without a word.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPTIONAL = {"efiongs-fomo-pm"}  # needs herdr-desktop, so the manifest does not list it
SKILLS = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and p.name not in OPTIONAL)
EXTENSION = "skills/efiongs-fomo-linear/pi-extension/deny-paths.ts"


def listed(paths):
    return sorted(Path(p).as_posix().removeprefix("./") for p in paths)


def test_pi_package_lists_every_skill_but_the_pm_and_every_agent():
    pi = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["pi"]

    assert listed(pi["skills"]) == [f"skills/{s}" for s in SKILLS]
    assert pi["subagents"]["agents"] == ["./agents"]
    assert listed(pi["extensions"]) == [EXTENSION]
    for path in listed(pi["skills"] + pi["extensions"]):
        assert (ROOT / path).exists(), path
    assert all((ROOT / "skills" / s / "SKILL.md").is_file() for s in SKILLS)
