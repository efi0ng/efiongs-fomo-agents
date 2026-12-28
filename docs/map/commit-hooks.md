---
paths:
  - .github/scripts/denylist-scan.sh
  - .github/scripts/install-gitleaks.sh
  - tests/hooks
  - factory.toml
---
# Commit hooks and the denylist

## What it is
The checks that keep secrets and private terms out of this public repository: the Factory's hooks ([`cmd/hooks`](https://github.com/efi0ng/efiongs-fomo/blob/main/cmd/hooks/README.md) of `efiongs-fomo`) at commit and push, and the workflows' scans.

* `factory.toml` `[hooks]` turns on `private_terms` and `noreply_identity` beside the secret scan, with no steps of its own. The repository tracks no hook file.
* `factory.toml` `[agents]` is what places the package and the launcher, which the hooks run, in the clone; `.fomo/`, `.fomo.lock` and `.fomo-bin/` are kept out of git by the clone's exclude file, which `install` writes.
* `.github/scripts/denylist-scan.sh [--required] FILE...`: the workflows' scan. It reads the terms from the `DENYLIST` environment variable (a repository secret) and fails naming only the file. Without the secret it warns and skips, unless `--required`.
* `.github/scripts/install-gitleaks.sh`: installs the `GITLEAKS_VERSION` Linux build after checking the archive against the release's checksums.
* `tests/hooks/denylist_scan_test.sh`: tries the scan with a made-up term; the `check` workflow runs it.

## Runs on
The hooks in a clone where `fomo hooks on` has run, its worktrees included, with git 2.36 or newer and gitleaks 8.30.1 or newer on the path; the scripts on the GitHub runners.

## Used by
Every commit and push in such a clone; the `check` workflow (full-history scans, the scan's test) and the release job ([release](release.md)).

## Touches
The denylist file, outside the repository: its path comes from `git config aft.denylist` or `AFT_DENYLIST`, never a committed default. Terms are one per line, case-insensitive plain text, `#` starts a comment.

## Gotchas
* Turning them on: place the launcher ([joining guide](../joining.md)), `git config aft.denylist <path>`, `.fomo-bin/fomo hooks on`; `plan new`, `dev-pod up` and `dev-pod target setup` run the last one. A clone with `core.hooksPath` set runs `git config --unset core.hooksPath` first: where it names a folder that is gone, git runs no hook and says nothing.
* Every worktree runs the main checkout's launcher and `[hooks]` table, so a branch cannot try its own hook change by committing it.
* A hook with no denylist, an unreadable one or one with no terms refuses the commit; it never skips.
* The local hooks name the matching term; the workflows' scan never does, because its terms are a secret.
* The workflows' scan without the secret passes with a warning, so on a pull request from a fork it checks nothing.

## Avoid
* `--no-verify`, or any change to `core.hooksPath`, to get a commit through.
* A denylist term, or the path to the denylist, in a committed file or a commit message.

## Removed
`.githooks/` (`pre-commit`, `commit-msg`, `aft-common.sh`) and `tests/hooks/hooks_test.sh`: the Factory's hooks replaced them (VRL-1359).

## Quality
Not assessed.
