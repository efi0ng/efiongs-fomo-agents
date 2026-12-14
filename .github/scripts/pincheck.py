"""Decides whether a pull request is a pure tools pin, and builds a pin's change file and commit text.

A pure pin changes exactly `skills/efiongs-fomo-map/scripts/tools-manifest.json` and one
`changes/pin-suite-<suite>.md`; the manifest is byte for byte the `manifest.json` of the published
release its suite names, made by the release App's bot user; the manifest asset was uploaded by that same bot; the change file is added (not renamed in) and the manifest
modified; the change file and every commit are the text this module builds. Anything unreadable or unexpected is not pure.

    python .github/scripts/pincheck.py --repo efi0ng/efiongs-fomo-agents --pr 12 --sha <head sha>

Exits 0 for a pure pin; 1 with one `pincheck: not pure: <reason>` line otherwise, errors included.
The pin workflow imports `change_file_text` and `commit_message` so the two cannot drift.
"""

import argparse
import importlib.util
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = "skills/efiongs-fomo-map/scripts/tools-manifest.json"
CARD_LINE = "Card-checked: docs/map/map-launcher.md"
RELEASE_BOT = "factory-agent-release-bot[bot]"
SUITE_REPO = "efi0ng/efiongs-fomo"
API = "https://api.github.com"


def _tools():
    spec = importlib.util.spec_from_file_location("tools", ROOT / "skills/efiongs-fomo-map/scripts/tools.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def change_file_path(suite):
    return f"changes/pin-suite-{suite}.md"


def commit_subject(suite):
    return f"Pin the tools at suite {suite}"


def commit_message(suite, card_checked=False):
    subject = commit_subject(suite)
    return f"{subject}\n\n{CARD_LINE}\n" if card_checked else f"{subject}\n"


def change_file_text(old, new):
    """old, new: parsed manifests. MAJOR when a tool moves a MAJOR version, else PATCH, then pin_report's lines."""
    lines = _tools().pin_report(old, new)
    bump = "MAJOR" if any(line.endswith("  MAJOR") for line in lines) else "PATCH"
    return "\n".join([bump, "", *lines]) + "\n"


def _manifest(data, what):
    parsed = json.loads(data)
    if not (isinstance(parsed, dict) and isinstance(parsed.get("suite"), str) and isinstance(parsed.get("tools"), dict)):
        raise ValueError(f"{what} is not a suite manifest")
    return parsed


def reason(changed, old_bytes, new_bytes, change_text, messages, published_bytes, release_author, asset_uploader):
    """The reason the pull request is not a pure pin, or None. Any error is a reason.

    changed: one (filename, status, previous_filename) per file of the pull request.
    """
    try:
        return _reason(changed, old_bytes, new_bytes, change_text, messages, published_bytes, release_author, asset_uploader)
    except Exception as error:  # fail closed: whatever cannot be read or compared is not pure
        return f"could not read or compare the pin: {type(error).__name__}: {error}"


def _reason(changed, old_bytes, new_bytes, change_text, messages, published_bytes, release_author, asset_uploader):
    new = _manifest(new_bytes, "the new manifest")
    old = _manifest(old_bytes, "the old manifest")
    suite = new["suite"]
    expected_files = {MANIFEST_PATH, change_file_path(suite)}
    names = [name for name, _, _ in changed]
    if len(names) != len(set(names)) or set(names) != expected_files:
        return f"the changed files are not exactly the manifest and {change_file_path(suite)}"
    for name, status, previous in changed:
        wanted = "modified" if name == MANIFEST_PATH else "added"
        if status != wanted or previous:
            return f"{name} is {status!r}{f' (renamed from {previous})' if previous else ''}, not {wanted}"
    if published_bytes is None:
        return f"suite {suite} has no published manifest.json"
    if new_bytes != published_bytes:
        return f"the manifest is not byte for byte the manifest.json published for suite {suite}"
    if release_author != RELEASE_BOT:
        return f"the release {suite} was made by {release_author!r}, not {RELEASE_BOT}"
    if asset_uploader != RELEASE_BOT:
        return f"the manifest.json of release {suite} was uploaded by {asset_uploader!r}, not {RELEASE_BOT}"
    if change_text != change_file_text(old, new):
        return f"{change_file_path(suite)} is not the change file built from the old and new manifests"
    allowed = {commit_message(suite), commit_message(suite, card_checked=True)}
    if not messages:
        return "the pull request has no commits"
    for message in messages:
        if message.strip() + "\n" not in allowed:
            return f"a commit message is not '{commit_subject(suite)}' with at most the Card-checked line: {message.splitlines()[0] if message.strip() else ''!r}"
    return None


def _get(url, accept="application/vnd.github+json", auth=True):
    headers = {"Accept": accept, "User-Agent": "pincheck"}
    # auth=False for the release asset: its download redirects to signed storage, which may refuse an Authorization header
    if auth and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as response:
        return response.read()


def _pages(url):
    items, page = [], 1
    while True:
        batch = json.loads(_get(f"{url}{'&' if '?' in url else '?'}per_page=100&page={page}"))
        items += batch
        if len(batch) < 100:
            return items
        page += 1


def _raw(repo, path, ref):
    return _get(f"{API}/repos/{repo}/contents/{path}?ref={ref}", accept="application/vnd.github.raw+json")


def fetch_and_check(repo, number, sha):
    """The thin outer part: reads the pull request and the release, then asks `reason`."""
    pull = json.loads(_get(f"{API}/repos/{repo}/pulls/{number}"))
    if pull["head"]["sha"] != sha:
        return f"the pull request head is {pull['head']['sha']}, not the checked {sha}"
    changed = [(item["filename"], item["status"], item.get("previous_filename")) for item in _pages(f"{API}/repos/{repo}/pulls/{number}/files")]
    messages = [item["commit"]["message"] for item in _pages(f"{API}/repos/{repo}/pulls/{number}/commits")]
    old_bytes = _raw(repo, MANIFEST_PATH, pull["base"]["sha"])
    new_bytes = _raw(repo, MANIFEST_PATH, sha)
    others = [name for name, _, _ in changed if name != MANIFEST_PATH]
    change_text = _raw(repo, others[0], sha).decode("utf-8") if len(others) == 1 else None
    published, author, uploader = None, None, None
    try:
        suite = _manifest(new_bytes, "the new manifest")["suite"]
        release = json.loads(_get(f"{API}/repos/{SUITE_REPO}/releases/tags/{suite}"))
        author = release["author"]["login"]
        asset = next(a for a in release["assets"] if a["name"] == "manifest.json")
        uploader = asset["uploader"]["login"]
        published = _get(asset["url"], accept="application/octet-stream", auth=False)
    except Exception:  # no release, no asset or an unreadable manifest: `reason` words it
        pass
    return reason(changed, old_bytes, new_bytes, change_text, messages, published, author, uploader)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--pr", required=True, type=int)
    parser.add_argument("--sha", required=True, help="the head commit being checked")
    args = parser.parse_args(argv)
    try:
        why = fetch_and_check(args.repo, args.pr, args.sha)
    except Exception as error:
        why = f"could not read the pull request: {type(error).__name__}: {error}"
    if why:
        print(f"pincheck: not pure: {why}")
        return 1
    print("pincheck: pure pin")
    return 0


if __name__ == "__main__":
    sys.exit(main())
