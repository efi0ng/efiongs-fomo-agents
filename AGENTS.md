# Agent rules for FOMO plans

For a FOMO plan, each rule here replaces the starting checkout's rule on the same topic; that checkout's own quality profile, principles, submit, checks, map, release and landing rules do not apply here. The Factory's ranking and principles are `efiongs-fomo`'s ([quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md), [principles](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/principles.md)); this repository's checks are on its own [quality profile](docs/map/quality-profile.md). To read `efiongs-fomo`'s two cards in any harness, run `git clone --depth 1 https://github.com/efi0ng/efiongs-fomo` into a temporary folder, then read its `docs/map/principles.md` and `docs/map/quality-profile.md`.

## Start

A session starts in a checkout of the private project that carries the synced `linear-factory-*` skills, the Linear client, the App's settings and `.fomo-bin/fomo`, with this repository's clone beside it. The package is installable, but a session still starts there for the GitHub App, the Linear login and the progress command. `plan new` and `plan submit` take it as `--settings-from <starting checkout>`; the Linear client runs from its root as `.fomo-bin/fomo linear` with its Linear login; `--checkout` takes the worktree's absolute path.

## Team and slugs

Team `FOMO`: lists and creates use `--team FOMO` and no `--label`. A plan's slug is `fomo-<n>-<words>`; when a plan moves to another issue, its old slug is replaced when it is refined.

## Branch and worktree

One branch per plan, `wip/<plan>`, made from the clone with `<starting checkout>/.fomo-bin/fomo plan new <plan> --settings-from <starting checkout>`: it makes `../efiongs-fomo-agents-worktrees/<plan>` from `origin/main` and sets the worktree's push to go as the App, so a plain `git push` works. On a dev pod the clone and its worktrees sit whole under `/home/agent` (not `/tmp`, `/work`, a symlink or a dot-folder), where the idle guard sees unpushed work. Turn the hooks on in the clone (`.fomo-bin/fomo hooks on`, with the launcher and a denylist as `CONTRIBUTING.md` says) and never bypass them. There is no rule to push after every commit.

## Language

This repository holds no Python file (its `check` refuses a tracked one), so a plan never proposes Python here. The review run's catching tests are Go tests in `catch/`, never committed.

## Commits

* Identity: `efi0ng-agent-eva[bot] <364180860+efi0ng-agent-eva[bot]@users.noreply.github.com>`, set in the worktree's own configuration: `git config extensions.worktreeConfig true` in the clone, then `git config --worktree user.name ...` and `git config --worktree user.email ...` in the worktree. A plain `git config` would make every commit in the clone agent-eva's.
* Trailers: `Part of FOMO-<step>`; a step's last commit ends with `Completes FOMO-<step>`. A commit never uses a closing word on the plan.
* Push with a plain `git push` from the worktree: `plan new` made it push as the App, never as the owner (an approval by whoever pushed last does not count).
* A commit outside a step (the closing commit, a fix after the steps) ends with `Part of FOMO-<plan>`.
* The repository is public: nothing private enters a file, a commit message or a path.

## Progress log

The log goes where the skills say, never on the branch. Where they name the project's progress command, it is the starting checkout's, run from its root with `append --checkout <worktree>`; `--checkout` takes the worktree's absolute path. It holds nothing private and names worktrees by relative path.

## Verification

The checks, the test level and what only the owner checks are on the [quality profile](docs/map/quality-profile.md). A change to `skills/`, `agents/`, `docs/templates/` or a manifest carries a change file, as `CONTRIBUTING.md` says. Commit `.gitignore` entries for build output before the first test run.

## Review run at Shipping

Once the steps are done and the head is pushed with a draft pull request open, its check (`check (draft)`) green, review the branch by `efiongs-fomo`'s [review run](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/review-run.md), with this repository's `review.toml` as `--config` (one `gotest` test entry, catch folder `catch`, where the review writes Go tests). The prose test is that recipe's `review needed` with this repository's excludes: `--exclude 'docs/,*.md,changes/,LICENSE' --min-lines 1 --count-deleted`. `skills/` is not excluded whole: `*.md` covers skill text, and a change to any other file there (the pin, the report templates) is code. A prose-only branch gets the plan challenger in branch mode instead; where the run prints `review: not run (<reason>)`, so does the challenger. This replaces the Landing section's "plan challenger" review.

## Closing

Lasting facts go on the cards in `docs/map/`. The map steward closes the plan on its branch; then, with the branch's own pin (not the starting checkout's): run `sh .github/scripts/setup-fomo.sh .` (it fetches the `fomo` of this branch's own pin and prints the `PATH` to use), then `fomo map-check check` and `fomo map-check coupling --base origin/main` with that `PATH`, pass, and a card a change leaves unedited is named in a `Card-checked: docs/map/<card>.md` line. Only the map caretaker's commits carry `Card-reviewed:`. The closing commit goes on the branch before the pull request is readied. After the merge, the worktree and the branch are removed from the clone, by whoever next works in the clone if the session has ended.

## Landing

One pull request into `main`, from the worktree: `<starting checkout>/.fomo-bin/fomo plan submit <plan> --draft --settings-from <starting checkout> [--review-file <file>]`. It pushes, opens the draft and writes `Closes FOMO-<plan>` itself. The branch review is the Shipping rule above.

When the draft's check (`check (draft)`) is green, run the same command without `--draft`: it marks the pull request ready and turns on auto-merge, and refuses a review file that does not quote each card invariant the branch adds or changes in its section `Invariants, as on the cards`. Where `gh` is installed, wait for `check` first with `gh pr checks <n> --repo efi0ng/efiongs-fomo-agents --watch` in the background; where it is not (a dev pod), do not wait: the ruleset and auto-merge hold the merge until `check` passes. Then the session sets the plan In Review with the client and stops. The owner's approval merges it, and Linear moves the plan to Done. A pure pin PR from the release App merges without the owner ([map launcher](docs/map/map-launcher.md)); the kinds of change that do are listed on `efiongs-fomo`'s [quality profile](https://github.com/efi0ng/efiongs-fomo/blob/main/docs/map/quality-profile.md); a hand-made pin waits for the owner. There is no PR watch here.

A merge that brings a change file is tagged `v<major>.<minor>.<patch>` by the release; a session writes and tags no release.
