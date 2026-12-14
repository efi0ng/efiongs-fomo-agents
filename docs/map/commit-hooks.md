---
paths:
  - .githooks
  - .github/scripts/denylist-scan.sh
  - .github/scripts/install-gitleaks.sh
  - tests/hooks
---
# Commit hooks and the denylist

## What it is
The checks that keep secrets and private terms out of a public repository, locally at commit time and in the workflows.

* `.githooks/pre-commit`: refuses a commit when the author or committer identity is not a `users.noreply.github.com` address or holds a denylist term, when `gitleaks` finds a secret in the staged changes (or is missing), or when a staged file's name or content holds a denylist term.
* `.githooks/commit-msg`: refuses a message (comment lines left out) that holds a denylist term.
* `.githooks/aft-common.sh`: sourced by both; loads the denylist and matches terms.
* `.github/scripts/denylist-scan.sh [--required] FILE...`: the workflows' scan. It reads the terms from the `DENYLIST` environment variable (a repository secret) and fails naming only the file. Without the secret it warns and skips, unless `--required`.
* `.github/scripts/install-gitleaks.sh`: installs the `GITLEAKS_VERSION` Linux build after checking the archive against the release's checksums.
* `tests/hooks/hooks_test.sh` and `denylist_scan_test.sh`: try the hooks and the scan in a throwaway repository with a made-up denylist.

## Runs on
The hooks on any machine with POSIX `sh` and `gitleaks` on the path; the scripts on the GitHub runners.

## Used by
Every commit in a checkout with `core.hooksPath` set to `.githooks`; the `check` workflow (full-history scans, the two tests) and the release job ([release](release.md)).

## Touches
The denylist file, outside the repository: its path comes from `git config aft.denylist` or `AFT_DENYLIST`, never a committed default. Terms are one per line, case-insensitive plain text, `#` starts a comment.

## Gotchas
* A hook with no denylist, an unreadable one or one with no terms refuses the commit; it never skips.
* The local hooks name the matching term; the workflows' scan never does, because its terms are a secret.
* The workflows' scan without the secret passes with a warning, so on a pull request from a fork it checks nothing.

## Avoid
* `--no-verify`, or any change to `core.hooksPath`, to get a commit through.
* A denylist term, or the path to the denylist, in a committed file or a commit message.

## Removed
None known.

## Quality
Not assessed.
