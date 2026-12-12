"""The change-file rule: a package change with no valid change file is refused."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github/scripts/changecheck.py"
spec = importlib.util.spec_from_file_location("changecheck", SCRIPT)
changecheck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(changecheck)


@pytest.mark.parametrize(
    ("changed", "bumps", "ok"),
    [
        (["skills/efiongs-fomo-map/SKILL.md"], {}, False),
        (["agents/efiongs-fomo-step-executor.md", "changes/x.md"], {"changes/x.md": "minor"}, False),
        (["docs/templates/factory.toml", "changes/x.md"], {"changes/x.md": ""}, False),
        (["skills/efiongs-fomo-map/SKILL.md", "changes/x.md"], {"changes/x.md": "PATCH"}, True),
        (["docs/templates/AGENTS.md", "changes/x.md"], {"changes/x.md": "MINOR"}, True),
        (["README.md", "tests/test_headers.py"], {}, True),
    ],
)
def test_change_file_rule(changed, bumps, ok):
    assert (changecheck.problems(changed, bumps) == []) is ok
