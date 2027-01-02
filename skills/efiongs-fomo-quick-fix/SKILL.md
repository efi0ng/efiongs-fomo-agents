---
name: efiongs-fomo-quick-fix
description: "Use when the owner asks for a quick fix, fast fix or fast lane on a small Linear issue whose cause and cure are already known, without refinement. Triggers: \"quick fix\", \"fast fix\", \"fast lane\". Rules shared with efiongs-fomo-linear/references/conventions.md, read first."
---

# efiongs-fomo: quick fix

A small, already-diagnosed fix goes from issue to pull request. It skips refinement and nothing
else: it is scoped, tried, reviewed and logged, and the session stops at submit. Rules live in the
project's `AGENTS.md` or `efiongs-fomo-linear/references/conventions.md`; this skill gives
conditions and order.

## When it applies

Only on the owner's word, asked directly or relayed by the PM; quote it and its source in the
start comment. Without it, stop and ask. When another session already has the issue (In Progress,
In Review or `refining`), stop and change nothing.

All must hold:

* the cause and the cure are known, and the fix is clear and low-risk;
* the issue has the project's label (`AGENTS.md`) and no sub-issues;
* no owner decision is open (money, significant product change, compatibility);
* no new mechanism (such as a new command, tool, service or stored format), and no UI change
  needing judgement by screenshot.

The owner's word covers one paid branch review for each of the fix's pull requests, within the
project's caps. A second review of the same pull request needs the owner's word.

## Ask the owner

There is one way to ask, at the start or part-way:

* **At the start**, before any code: a condition does not hold, or the only real try of the fix
  needs the owner or money.
* **Part-way:** the cause or the cure is not what your short plan said, or a condition no longer
  holds. One more file, or a small related fix, is no reason to stop.

Put the issue back to Todo with `needs owner` and assign the owner. Write the comment in its shape
(conventions, "Labels") with every reason at once and the choice: carry on, or make it a plan. For
a real try, carrying on means one of: try it with the owner, spend, or go on untried. Report, and
stop: pushed commits and the worktree stay. The owner's answer settles that reason; do not ask it again.

## Order

No steps, no evidence plan, and no Refined status.

1. Set the issue In Progress, with the client and login `AGENTS.md` names. Set the slug the branch
   scheme needs, with words after the number; rename the tab only where `AGENTS.md` says how. Make
   the plan worktree as `AGENTS.md` says; never use the main checkout.
2. Run the `efiongs-fomo-impact-scanner` subagent with the issue's text and the worktree's path,
   and ask for a short scan. The worktree comes first: a main checkout is often behind the default
   branch. Check every condition with the scan in hand, before any code.
3. Write the short plan: what changes; what must be true once it is in; what else it touches; how
   it is tried for real. It goes in the start comment and, as the first entry, in the progress
   log. Then go straight on: do not wait for the owner.
   Start comment. Reader uses (the owner; a later session): the owner's words and their source;
   the short plan. Shape: `Quick fix on the owner's word:` the quote and source; then `Changes:`
   (by file or area), `Then true:`, `Touches:` and `Try:`. Example:
   `references/examples/quick-fix-start-comment.md`.
4. Fix, with its proof: a behaviour change gets a test on inputs it builds; a removal or a wording
   change needs none beyond the checks the project runs at submit. Open the cards of the files you
   change (the code beats a card that disagrees); add the change files and the cards the checks
   name. Commits end `Part of` the issue, never a closing word; push after the first. The fix
   commit carries no `Card-checked:` line. For each affected card that needs no edit, a commit of
   its own after the fix, changing only cards (`docs/map/`), carries
   `Card-checked: docs/map/<card>.md`; with no card edited it is `git commit --allow-empty`.
5. Try it for real, the way the owner would use it. Try it again when a later fix changes what was
   tried.
6. Review it (below).
7. Merge the target into the branch; submit by the project's route with the description; In Review.
8. Stop at submit, on any machine: no PR watch. Report through the channel the prompt names,
   else the start comment and the pull request are the report. Leave the worktree and branch.

## Scope

The fix, plus what the conventions' "Findings" rule adds: what the change leaves behind and what the
guide it names says to fix, in the same pull request. A deviation from the issue's stated fix that
changes what the owner gets or must do is one default comment on the issue
(`efiongs-fomo-prose/references/issue-writing.md`), when it happens.

## The review

A quick fix gets the branch review that a plan of the same kind gets: the paid pod review for code,
the plan challenger in branch mode for prose only, or what `AGENTS.md` names. Follow steps 1 and 2
of `efiongs-fomo-orchestration/references/shipping.md`, "The branch review": a draft pull request,
then the review. Where they hand work to an executor, you do it. For a quick fix:

* The reviewer gets the issue as the plan and your short plan in place of the steps. Where you fill
  the review prompt yourself (`review run`), fill its steps blank with `(the plan has no steps)` and then the
  short plan, named as the one that starts the progress log: the pod cannot open a log path.
* Where no pod review can run, the challenger alone reviews: no quality checker.

## The log

Write it with the project's progress command
(`append --plan <slug> --step <issue key> --role orchestrator`), so that it reads as a plan's does:
the short plan; the fix's commit; what was tried and its result, or why it was not; the review's
outcome; each `Finding:` line (`efiongs-fomo-quality/references/findings.md`).

## The description

There is no map steward and no report page: you edit the cards, and the pull request description is
the report. It is the PR description in its ordinary shape
(`efiongs-fomo-orchestration/references/shipping.md`, "The PR description"), with no record,
deviations, commits, commands or conditions added. Its Quality part has the review's line as
Shipping shapes it, and one line `Tried for real: <what, and its result>` or
`Tried for real: no, <why>`. Where the project's submit writes the `Closes` line, leave it out.
Pass the text at submit as `AGENTS.md` says. Example:
`references/examples/quick-fix-description.md`, for a project whose submit writes that line.

## After submit

A session told how the pull request ended (by the owner, the PM, or the project's landing):

* **Landed:** comment on the issue in the form of the Landed comment
  (`efiongs-fomo-orchestration/references/shipping.md`; on a red landing, also the escaped
  issue the landing filed); update the main checkout and remove the worktree and branch as
  `AGENTS.md` says.
* **Not landed:** follow `AGENTS.md` for a landing that does not land: fix a failure the branch
  caused and submit again. A stop (no machine fit) or a result asking for re-approval is not the
  branch's failure: label `needs owner`, ask for re-approval, push nothing. The issue stays In
  Review.

Each wait on the owner here: `needs owner`, a comment in its shape (conventions, "Labels"), the owner assigned, a report. Any other comment above, except the start and landed ones, is a default comment (`efiongs-fomo-prose/references/issue-writing.md`).

## A project with no pull request

Where `AGENTS.md` says commits go straight to the target, run the challenger in branch mode before
the push, then push as it says and run no PR watch. The closing comment gives the commit, the
review's line and the `Tried for real` line; set the issue Done (In Review if the owner has
checks).
