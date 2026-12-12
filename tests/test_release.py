"""The release logic: the next version, the changelog, the tag, and what it refuses."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github/scripts/release.py"
spec = importlib.util.spec_from_file_location("release", SCRIPT)
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)


def test_next_tag_is_the_largest_bump_over_the_highest_tag_by_number():
    changes = {"a.md": "PATCH\nFix a.\n", "b.md": "MINOR\nAdd b.\n"}
    assert release.plan(changes, ["v0.9.0", "v0.10.0", "v0.2.0", "latest", "v1.0"], "")["tag"] == "v0.11.0"
    assert release.plan({"a.md": "MAJOR\nBreak.\n"}, [], "")["tag"] == "v1.0.0"
    assert release.plan({"a.md": "PATCH\nFix.\n"}, ["v0.1.0"], "")["tag"] == "v0.1.1"


def test_changelog_section_goes_above_the_older_ones():
    older = release.plan({"a.md": "MINOR\nFirst.\n"}, [], "")["changelog"]
    assert older == "# Changelog\n\n## 0.1.0\n\nFirst.\n"
    newer = release.plan({"b.md": "PATCH\nSecond.\n\nMore.\n"}, ["v0.1.0"], older)
    assert newer["changelog"] == "# Changelog\n\n## 0.1.1\n\nSecond.\n\nMore.\n\n## 0.1.0\n\nFirst.\n"
    assert newer["tag_message"].startswith("v0.1.1\n\nSecond.")


@pytest.mark.parametrize(
    ("changes", "tags", "why"),
    [
        ({}, ["v0.1.0"], "no change files"),
        ({"a.md": "minor\nNotes.\n"}, [], "first line"),
        ({"a.md": "MINOR\n"}, [], "no notes"),
        ({"a.md": "MINOR\nNotes.\n", "b.md": "BIG\nNotes.\n"}, [], "first line"),
    ],
)
def test_refuses_before_anything_is_written(changes, tags, why):
    with pytest.raises(release.ReleaseError, match=why):
        release.plan(changes, tags, "")


def test_an_existing_tag_is_refused():
    with pytest.raises(release.ReleaseError, match="never overwritten"):
        release.ensure_unpublished("v0.1.0", ["v0.1.0"])
    assert release.ensure_unpublished("v0.1.1", ["v0.1.0"]) == "v0.1.1"


def test_prepare_writes_the_changelog_and_leaves_no_change_file(tmp_path):
    (tmp_path / "changes").mkdir()
    (tmp_path / "changes" / "x.md").write_text("MINOR\nNotes.\n")
    tag = release.prepare(tmp_path, [], tmp_path / "m", tmp_path / "t")
    assert tag == "v0.1.0"
    assert list((tmp_path / "changes").glob("*.md")) == []
    assert "## 0.1.0" in (tmp_path / "CHANGELOG.md").read_text()
    # a push with no change file (the release commit's own) refuses: no commit, no tag
    with pytest.raises(release.ReleaseError, match="no change files"):
        release.prepare(tmp_path, [tag], tmp_path / "m", tmp_path / "t")
