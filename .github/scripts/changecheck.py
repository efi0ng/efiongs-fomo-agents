"""Fails a pull request that changes the package without adding a change file.

The package is `skills/`, `agents/`, `docs/templates/` and the plugin and package manifests. Such a pull
request must add `changes/<name>.md` whose first line is MAJOR, MINOR or PATCH.

    python .github/scripts/changecheck.py --base origin/main
"""

import argparse
import subprocess
import sys
from pathlib import Path

PACKAGE_PREFIXES = ("skills/", "agents/", "docs/templates/", ".claude-plugin/")
PACKAGE_FILES = ("package.json",)
BUMPS = ("MAJOR", "MINOR", "PATCH")


def is_package_path(path):
    return path.startswith(PACKAGE_PREFIXES) or path in PACKAGE_FILES


def is_change_file(path):
    parts = path.split("/")
    return len(parts) == 2 and parts[0] == "changes" and parts[1].endswith(".md")


def problems(changed, bumps):
    """changed: every path the pull request touches. bumps: the added change files, path -> first line."""
    if not any(is_package_path(path) for path in changed):
        return []
    if not bumps:
        return ["the package changed, so changes/<name>.md must be added (first line MAJOR, MINOR or PATCH)"]
    return [f"{path}: first line is {first!r}, not one of {', '.join(BUMPS)}" for path, first in sorted(bumps.items()) if first not in BUMPS]


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.splitlines()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True, help="the ref the pull request is compared with, e.g. origin/main")
    base = parser.parse_args().base
    changed = git("diff", "--name-only", f"{base}...HEAD")
    added = [path for path in git("diff", "--name-only", "--diff-filter=A", f"{base}...HEAD") if is_change_file(path)]
    bumps = {path: (Path(path).read_text(encoding="utf-8").splitlines() or [""])[0].strip() for path in added}
    found = problems(changed, bumps)
    for problem in found:
        print("changecheck:", problem)
    print(f"changecheck: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
