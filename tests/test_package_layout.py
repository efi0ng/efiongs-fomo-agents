"""The agents are one file each with the keys every harness loads, and bundled-file paths resolve.

A key a harness does not know is ignored, but a missing `name`, a `model` or a bash rule makes an agent
load in one harness and not in another, without a word. A path to a skill's file that is not there, or an
agent that names a skill's folder instead of loading the skill by name, breaks the same way.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
AGENTS = sorted((ROOT / "agents").glob("*.md"))

# Claude Code, OpenCode and PI (pi-subagents) all load `name`, `description`, `mode` and `permission`;
# `disallowedTools` is read by Claude Code only and `inheritSkills` by pi-subagents only.
AGENT_KEYS = {"name", "description", "mode", "permission", "disallowedTools", "inheritSkills"}


def header(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return lines[1 : lines.index("---", 1)]


@pytest.mark.parametrize("path", AGENTS, ids=lambda p: p.stem)
def test_agent_keys_are_the_shared_set(path):
    lines = header(path)
    keys = {m.group(1): (m.group(2) or "") for m in (re.match(r"^([A-Za-z_][\w-]*):(?: (.*))?$", line) for line in lines) if m}
    assert set(keys) <= AGENT_KEYS, f"keys outside the shared set: {sorted(set(keys) - AGENT_KEYS)}"
    assert keys["name"] == path.stem and keys["mode"] == "subagent"
    assert keys.get("inheritSkills") == "true", "without inheritSkills: true a pi-subagents child sees no skills"
    assert not any(line.strip().startswith("bash") for line in lines), "a bash rule is not shared by all harnesses"


PATH = r"(?:references|scripts)/[\w./-]*\w/?"
# A skill's name, with the path after it if it has one; or a path with no skill in front.
BUNDLED = re.compile(rf"(?P<skill>efiongs-fomo-[a-z-]*[a-z])(?:/(?P<own>{PATH}))?|(?<![\w/.<-])(?P<bare>{PATH})")
# A skill's folder named by a placeholder or by where a harness keeps it.
FOLDER_NAMED = re.compile(r"<efiongs-fomo[^>]*>|skill's folder|\.(?:claude|opencode|pi|skillshare)/|\.\./")


def unresolved(text, own_skill):
    """Bundled-file paths in text that name no file. A path with no skill in front belongs to
    own_skill; an agent has none, so a bare path in it is unresolved."""
    missing = []
    for match in BUNDLED.finditer(text):
        skill, path = (own_skill, match["bare"]) if match["bare"] else (match["skill"], match["own"])
        if path and (skill is None or not (SKILLS / skill / path).exists()):
            missing.append(f"{skill}/{path}")
    return missing


def test_bundled_file_paths_resolve_and_agents_name_no_skill_folder():
    """Every path in a skill or an agent resolves in the skills folder. The examples are left
    out: they are samples of another project's text, with paths of its own."""
    problems = []
    skill_texts = [p for p in sorted(SKILLS.glob("*/**/*.md")) if "examples" not in p.parts]
    for md in skill_texts + AGENTS:
        own = md.relative_to(SKILLS).parts[0] if md.is_relative_to(SKILLS) else None
        text = md.read_text(encoding="utf-8")
        problems += [f"{md.relative_to(ROOT).as_posix()}: {p}" for p in unresolved(text, own)]
        if own is None:
            problems += [f"{md.relative_to(ROOT).as_posix()}: names a skill folder: {m.group(0)}" for m in FOLDER_NAMED.finditer(text)]
    assert problems == []
