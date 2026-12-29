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

* The repository tracks no hook file. See [`factory.toml`](../../factory.toml) `[hooks]`.
* See [`factory.toml`](../../factory.toml) `[agents]` and the [installation guide](../joining.md#install-the-workflow).
* [`.github/scripts/denylist-scan.sh [--required] FILE...`](../../.github/scripts/denylist-scan.sh): the workflows' denylist scan.
* [`.github/scripts/install-gitleaks.sh`](../../.github/scripts/install-gitleaks.sh): the gitleaks installer.

## Runs on
The hooks in a clone set up for [commit checks](../../README.md#commit-checks); the scripts on the GitHub runners.

## Used by
The [`check` workflow](quality-profile.md) and the release job ([release](release.md)).

## Touches
The [local denylist file](../../README.md#commit-checks).

## Gotchas
* A clone whose `core.hooksPath` names a folder that is gone, as `.githooks` now is, runs no hook and says nothing. See [contributing](../../CONTRIBUTING.md).
* Every worktree runs the main checkout's launcher and `[hooks]` table, so a branch cannot try its own hook change by committing it [off-repo].
* A hook with no denylist, an unreadable one or one with no terms refuses the commit or push; it never skips [off-repo].
* The local hooks name the matching term; the workflows' scan never does, because its terms are a secret [off-repo].

## Avoid
* `--no-verify`, or any change to `core.hooksPath`, to get a commit through.
* A denylist term, or the path to the denylist, in a committed file or a commit message.

## Removed
`.githooks/` (`pre-commit`, `commit-msg`, `aft-common.sh`) and `tests/hooks/hooks_test.sh`: the Factory's hooks replaced them (VRL-1359).

## Quality
Not assessed.
