"""The documented first-download line (docs/joining.md) and .github/scripts/fetch-fomo.sh, run against a local HTTP stub.

The line and the script do the same thing: fetch `fomo` of a suite release, refuse it unless its sha256 is the one in that
release's manifest.json, and run it (the line: `fomo fomo-agents install`) or put it at a path (the script). The
PowerShell line cannot run here: it is run once on Windows when a suite release has `fomo`."""
import hashlib
import http.server
import json
import os
import platform
import re
import subprocess
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
RELEASES = "https://github.com/efi0ng/efiongs-fomo/releases"
KEYS = {("Linux", "x86_64"): "linux-amd64", ("Darwin", "arm64"): "darwin-arm64"}
KEY = KEYS.get((platform.system(), platform.machine()))
GOOD = b"#!/bin/sh\nprintf '%s\\n' \"$*\" > \"$FOMO_RECORD\"\n"  # a fomo that records its arguments
pytestmark = pytest.mark.skipif(KEY is None, reason="the sh line is for Linux x86-64 and macOS arm64")


def guide_block(language):
    text = (ROOT / "docs/joining.md").read_text()
    match = re.search(rf"```{language} first-download\n(.*?)\n```", text, re.S)
    assert match, f"docs/joining.md has no {language} first-download block"
    return match.group(1)


def manifest(sha, with_fomo=True):
    def entry(name, digest):
        return {"name": name, "sha256": digest}
    other = "0" * 64
    tools = {"fomo-agents": {"version": "1.0.0", "files": {KEY: entry(f"fomo-agents-{KEY}", other)}}}
    if with_fomo:
        tools["fomo"] = {"version": "0.0.0", "files": {k: entry(f"fomo-{k}", sha if k == KEY else other)
                                                      for k in ("darwin-arm64", "linux-amd64", "windows-amd64")}}
    return json.dumps({"suite": "v0.1.0", "tools": dict(sorted(tools.items()))}, indent=2)


@pytest.fixture
def stub():
    """A release server: manifest.json under latest/ and under download/v0.1.0/, and fomo-<key> served as set by the test."""
    state = {"files": {}}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            path = self.path.removeprefix("/latest/download/").removeprefix("/download/v0.1.0/")
            body = state["files"].get(path)
            self.send_response(200 if body is not None else 404)
            self.end_headers()
            self.wfile.write(body or b"")

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    state["url"] = f"http://127.0.0.1:{server.server_port}"
    yield state
    server.shutdown()


def serve(stub, listed, served, with_fomo=True):
    stub["files"] = {"manifest.json": manifest(hashlib.sha256(listed).hexdigest(), with_fomo).encode(), f"fomo-{KEY}": served}


def run_line(stub, tmp_path):
    line = guide_block("sh").replace(RELEASES, stub["url"])
    scratch = tmp_path / "tmp"
    scratch.mkdir()
    record = tmp_path / "record"
    env = {**os.environ, "TMPDIR": str(scratch), "FOMO_RECORD": str(record)}
    done = subprocess.run(["sh", "-c", line], cwd=tmp_path, env=env, capture_output=True, text=True)
    return done, record, scratch


def test_the_line_runs_the_fomo_whose_sha256_is_the_manifests_and_leaves_nothing_behind(stub, tmp_path):
    serve(stub, GOOD, GOOD)
    done, record, scratch = run_line(stub, tmp_path)
    assert done.returncode == 0, done.stderr
    assert record.read_text().strip() == "fomo-agents install"
    assert list(scratch.iterdir()) == []


def test_the_line_refuses_a_file_whose_sha256_is_not_the_manifests_and_runs_nothing(stub, tmp_path):
    serve(stub, GOOD, GOOD + b"# tampered\n")
    done, record, scratch = run_line(stub, tmp_path)
    assert done.returncode == 2 and "refused" in done.stderr
    assert not record.exists() and list(scratch.iterdir()) == []


def test_the_line_stops_when_the_suite_has_no_fomo(stub, tmp_path):
    serve(stub, GOOD, GOOD, with_fomo=False)
    done, record, _ = run_line(stub, tmp_path)
    assert done.returncode == 2 and "has no fomo" in done.stderr and not record.exists()


def run_script(stub, tmp_path, ref="latest"):
    dest = tmp_path / "out" / "fomo"
    done = subprocess.run(["sh", str(ROOT / ".github/scripts/fetch-fomo.sh"), stub["url"], ref, KEY, str(dest)],
                          capture_output=True, text=True)
    return done, dest


def test_the_script_puts_the_checked_fomo_at_the_path_for_a_tag_or_latest(stub, tmp_path):
    serve(stub, GOOD, GOOD)
    for ref in ("latest", "v0.1.0"):
        done, dest = run_script(stub, tmp_path, ref)
        assert done.returncode == 0, done.stderr
        assert dest.read_bytes() == GOOD and os.access(dest, os.X_OK)
        dest.unlink()


def test_the_script_refuses_other_bytes_and_tells_a_suite_without_fomo_apart(stub, tmp_path):
    serve(stub, GOOD, b"other")
    done, dest = run_script(stub, tmp_path)
    assert done.returncode == 2 and "refused" in done.stderr and not dest.exists()
    serve(stub, GOOD, GOOD, with_fomo=False)
    done, dest = run_script(stub, tmp_path)
    assert done.returncode == 4 and not dest.exists()
