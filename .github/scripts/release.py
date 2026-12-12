"""Prepares the package release from the change files in changes/.

    python .github/scripts/release.py prepare --message FILE --tag-message FILE

Run from the repository root with every tag fetched. Raises the version by the largest bump among the change
files, writes CHANGELOG.md (newest section first), deletes the change files, writes the commit and tag messages
and prints the tag. The workflow commits and tags; this decides. It refuses, writing nothing, when there is no
change file, a first line is not MAJOR, MINOR or PATCH, a change file has no notes, or the tag already exists.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

BUMPS = {"PATCH": 0, "MINOR": 1, "MAJOR": 2}
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")


class ReleaseError(Exception):
    pass


def last_version(tags):
    """The highest vX.Y.Z by number (v0.10.0 is above v0.9.0); other tags are ignored. (0, 0, 0) with none."""
    found = [tuple(int(part) for part in m.groups()) for m in map(TAG.match, tags) if m]
    return max(found, default=(0, 0, 0))


def parse_change(name, text):
    """(bump, notes) of a change file: the first line is the bump, the rest the notes."""
    first, _, rest = text.replace("\r\n", "\n").partition("\n")
    if first.strip() not in BUMPS:
        raise ReleaseError(f"changes/{name}: the first line must be MAJOR, MINOR or PATCH, not {first!r}")
    if not rest.strip():
        raise ReleaseError(f"changes/{name}: no notes after the first line")
    return first.strip(), rest.strip()


def raise_version(version, bump):
    major, minor, patch = version
    if bump == "MAJOR":
        return (major + 1, 0, 0)
    if bump == "MINOR":
        return (major, minor + 1, 0)
    return (major, minor, patch + 1)


def changelog_with(changelog, version, notes):
    """The changelog with a '## version' section above the newest one."""
    changelog = changelog.replace("\r\n", "\n") or "# Changelog\n"
    section = f"## {version}\n\n{notes}\n"
    head, sep, older = changelog.partition("\n## ")
    if sep:
        return f"{head}\n{section}\n## {older}"
    return f"{changelog.rstrip(chr(10))}\n\n{section}"


def ensure_unpublished(tag, tags):
    # The next tag is above every tag in `tags`, so this holds only if `tags` is stale or odd; the workflow also
    # asks origin before committing.
    if tag in tags:
        raise ReleaseError(f"{tag} already exists: a release is never overwritten")
    return tag


def plan(changes, tags, changelog):
    """changes: name -> file text. tags: every tag of the repository. Returns the release, or raises."""
    if not changes:
        raise ReleaseError("no change files: nothing to release")
    parsed = [parse_change(name, changes[name]) for name in sorted(changes)]
    largest = max((bump for bump, _ in parsed), key=BUMPS.get)
    version = ".".join(map(str, raise_version(last_version(tags), largest)))
    tag = ensure_unpublished(f"v{version}", tags)
    notes = "\n\n".join(notes for _, notes in parsed)
    return {
        "tag": tag,
        "changelog": changelog_with(changelog, version, notes),
        "message": f"Release {tag}\n",
        "tag_message": f"{tag}\n\n{notes}\n",
        "delete": sorted(changes),
    }


def prepare(root, tags, message_file, tag_message_file):
    changes_dir = root / "changes"
    changes = {p.name: p.read_text(encoding="utf-8") for p in sorted(changes_dir.glob("*.md"))}
    changelog_file = root / "CHANGELOG.md"
    changelog = changelog_file.read_text(encoding="utf-8") if changelog_file.exists() else ""
    release = plan(changes, tags, changelog)
    changelog_file.write_text(release["changelog"], encoding="utf-8", newline="\n")
    for name in release["delete"]:
        (changes_dir / name).unlink()
    Path(message_file).write_text(release["message"], encoding="utf-8", newline="\n")
    Path(tag_message_file).write_text(release["tag_message"], encoding="utf-8", newline="\n")
    return release["tag"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["prepare"])
    parser.add_argument("--message", required=True)
    parser.add_argument("--tag-message", required=True)
    args = parser.parse_args()
    tags = subprocess.run(["git", "tag", "--list"], check=True, capture_output=True, text=True).stdout.split()
    try:
        print(prepare(Path.cwd(), tags, args.message, args.tag_message))
    except ReleaseError as error:
        print(f"release: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
