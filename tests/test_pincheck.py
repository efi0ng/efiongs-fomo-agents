"""The pure-pin rule: only the exact pin of a published release by the release App passes."""

import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github/scripts/pincheck.py"
spec = importlib.util.spec_from_file_location("pincheck", SCRIPT)
pincheck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pincheck)

SUITE = "v0.20261215.1"


def manifest(suite, **versions):
    return {"suite": suite, "tools": {name: {"version": version} for name, version in versions.items()}}


def raw(parsed):
    return json.dumps(parsed, indent=2).encode()


OLD = manifest("v0.20261214.3", cistore="0.6.0", fomo="1.1.0")


def files(*names, **status):
    return [(name, status.get(name, "modified" if name == pincheck.MANIFEST_PATH else "added"), None) for name in names]


def case(new=None, **over):
    new = new or manifest(SUITE, cistore="0.7.0", fomo="1.2.0")
    new_bytes = raw(new)
    args = {
        "changed": files(pincheck.MANIFEST_PATH, pincheck.change_file_path(new["suite"])),
        "old_bytes": raw(OLD),
        "new_bytes": new_bytes,
        "change_text": pincheck.change_file_text(OLD, new),
        "messages": [pincheck.commit_message(new["suite"])],
        "published_bytes": new_bytes,
        "release_author": pincheck.RELEASE_BOT,
        "asset_uploader": pincheck.RELEASE_BOT,
    }
    args.update(over)
    return args


def refused(**over):
    return pincheck.reason(**case(**over))


def test_pure_pin_is_accepted():
    assert pincheck.reason(**case()) is None
    both = [pincheck.commit_message(SUITE), pincheck.commit_message(SUITE, card_checked=True)]
    assert refused(messages=both) is None


def test_change_file_is_major_when_a_tool_moves_major():
    major = manifest(SUITE, cistore="1.0.0", fomo="1.2.0")
    text = pincheck.change_file_text(OLD, major)
    assert text.splitlines()[0] == "MAJOR" and "cistore 0.6.0 -> 1.0.0  MAJOR" in text
    assert pincheck.change_file_text(OLD, manifest(SUITE, cistore="0.7.0", fomo="1.2.0")).startswith("PATCH\n")


def test_major_move_written_as_patch_is_refused():
    major = manifest(SUITE, cistore="1.0.0", fomo="1.2.0")
    patch = pincheck.change_file_text(OLD, manifest(SUITE, cistore="0.7.0", fomo="1.2.0"))
    assert "change file" in refused(new=major, change_text=patch)


@pytest.mark.parametrize(
    ("over", "word"),
    [
        ({"changed": files(pincheck.MANIFEST_PATH, f"changes/pin-suite-{SUITE}.md", "README.md")}, "changed files"),
        ({"changed": files(pincheck.MANIFEST_PATH)}, "changed files"),
        ({"changed": files(pincheck.MANIFEST_PATH, "changes/pin-suite-v0.20261215.2.md")}, "changed files"),
        ({"published_bytes": None}, "no published"),
        ({"release_author": "someone"}, "someone"),
        ({"release_author": None}, "None"),
        ({"asset_uploader": "someone"}, "uploaded by 'someone'"),
        ({"asset_uploader": None}, "uploaded by None"),
        ({"change_text": "PATCH\n\nsomething else\n"}, "change file"),
        ({"change_text": None}, "change file"),
        ({"messages": [pincheck.commit_message(SUITE) + "\nPart of FOMO-99\n"]}, "commit message"),
        ({"messages": [pincheck.commit_message("v0.20261215.2")]}, "commit message"),
        ({"messages": [pincheck.commit_message(SUITE), "Another commit"]}, "commit message"),
        ({"messages": [f"{pincheck.commit_message(SUITE)}\n{pincheck.CARD_LINE}\nCard-checked: docs/map/release.md\n"]}, "commit message"),
        ({"messages": []}, "no commits"),
        ({"old_bytes": b"{not json"}, "could not read"),
        ({"new_bytes": b"[]"}, "could not read"),
        ({"new_bytes": b"\xff"}, "could not read"),
    ],
)
def test_refusals_carry_a_reason(over, word):
    why = refused(**over)
    assert why and word in why


def test_manifest_one_byte_off_the_published_one_is_refused():
    published = case()["new_bytes"]
    why = refused(published_bytes=published + b"\n")
    assert "byte for byte" in why


def test_change_file_renamed_in_or_manifest_not_modified_is_refused():
    path = pincheck.change_file_path(SUITE)
    renamed = [(pincheck.MANIFEST_PATH, "modified", None), (path, "renamed", "docs/other.md")]
    assert "renamed" in refused(changed=renamed)
    assert "not added" in refused(changed=[(pincheck.MANIFEST_PATH, "modified", None), (path, "modified", None)])
    assert "not modified" in refused(changed=[(pincheck.MANIFEST_PATH, "added", None), (path, "added", None)])


def test_suite_named_differently_in_change_file_name_is_refused():
    other = manifest("v0.20261215.2", cistore="0.7.0", fomo="1.2.0")
    why = refused(new=other, changed=files(pincheck.MANIFEST_PATH, pincheck.change_file_path(SUITE)))
    assert "changed files" in why


def test_main_exits_non_zero_on_a_refusal_and_on_an_error(monkeypatch, capsys):
    monkeypatch.setattr(pincheck, "fetch_and_check", lambda *a: "an extra file")
    assert pincheck.main(["--repo", "o/r", "--pr", "1", "--sha", "x"]) == 1
    assert "not pure: an extra file" in capsys.readouterr().out

    def broken(*a):
        raise OSError("down")

    monkeypatch.setattr(pincheck, "fetch_and_check", broken)
    assert pincheck.main(["--repo", "o/r", "--pr", "1", "--sha", "x"]) == 1
    monkeypatch.setattr(pincheck, "fetch_and_check", lambda *a: None)
    assert pincheck.main(["--repo", "o/r", "--pr", "1", "--sha", "x"]) == 0
