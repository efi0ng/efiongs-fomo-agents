# Findings

Open this when you have a finding to weigh.

## What a finding is

An **incidental finding** is a problem with the product under development, or with the environment it is developed in, that was not part of the plan and that you found in the course of your work.

Not incidental:

* a defect in the plan's own work: its code, documents, plan or steps;
* what the plan's own change leaves behind (code, tests or docs that nothing uses any more): remove it.

## Rate it

Weigh it against the project's quality profile, its principles and the purpose of the work.

**Impact:** First ask what the thing is for, and whether it still does that. Not doing its job counts the same as doing it wrong: an error in place of the result is a failure, however clear the error. Refusing what it is meant to refuse is doing its job.

* **High:** breaks a quality profile priority or a principle outright, or stops the work.
* **Medium:** works against one, with a cost the owner would notice.
* **Low:** anything else, including harm that no priority or principle names.

**Likelihood:** first, has it happened (say where); then, how often is it likely to happen again?

* **High:** it has happened, and routine use will make it happen again.
* **Medium:** it has happened, and could again now and then or in a plausible setup.
* **Low:** it has not happened, or would need unusual conditions to happen again.

**Work not yet released** is the exception: a reviewer's or challenger's findings, and any defect in the plan's own new work. "It has not happened" does not make these Low. Ask how often it would happen once released: in routine use (High), now and then (Medium), or only in unusual conditions (Low). A fault that needs something to go wrong first is Medium only when that is known to happen in normal use: a setup that you can only imagine is not enough.

**What must already have gone wrong** limits the likelihood, in released and unreleased work alike. List it, counting one cause once. Leave out anything the code is there to handle.

* **Nothing:** rate it by how often that path is used.
* **One thing:** Medium at most, and only if it is known to happen in normal use. Otherwise Low.
* **Two or more:** Low.

The likelihood's reason names what you counted. This does not apply to a security fault: an attacker can cause the failures on purpose.

* Rate each fault of a group alone.
* Rate a standing condition by the harm it does, not by its being there.
* A cost in speed or tidiness is Low impact unless the finding gives a figure that the quality profile would notice.
* A fault shown only on purpose has not happened.

## What passes

A finding passes when its ratings pass the line for its kind and its proof holds.

* **Incidental:** impact High, and likelihood Medium or High.
* **The plan's own work**, for reviewers and challengers too: neither impact nor likelihood Low.
* A defect that stops a requirement being met is rated like any other: one that does so only in unusual conditions does not pass.

A failing check is always fixed, whatever its ratings.

## Proof

A finding needs proof only once its ratings pass. A line in the notes needs none.

* It has happened: a link to the run, pull request, log or commit.
* It would happen: a failing test, or a command and its output.
* A design objection: the exact line, and the principle or requirement it breaks.

Check your claim first: offer only proof that you opened or ran yourself and that showed the claim.

Then someone else gives a second opinion on "does this show the claim?", not only "does it exist?", by rerunning or opening the proof:

* for a subagent's finding, the session that started it;
* for the session's own finding, the `efiongs-fomo-fact-checker` subagent, called once for the batch.

With no proof, or proof that fails, do not act on the finding or report it, and make no second attempt. Its line says the proof was missing or failed.

## What to do with one that passes

* **A defect in the plan's own work:** fix it.
* **An incidental finding that materially impedes the work in hand, or stops the result meeting its requirements:** fix it in the course of the work.
* **A subagent** whose brief does not cover the fix returns the finding. The main session then chooses: overrule it and have the executor fix it, add a step to the plan, or ask the owner whether to file it, to do after the plan or as blocking the work.
* **Any other incidental finding:** neither fix nor file it. The main session lists it in its final report, and the owner chooses whether to file it.

**Filing.** No agent files a separate issue for an incidental finding, except when the owner gives permission, or when filing is part of the agent's role, as its own instructions say (for example a failed landing or a dependency advisory).

## The line

Every finding gets one line, incidental or in the plan's own work, whether it passes or not. So does a fault that a log, comment or document claims and that you checked and found unproven (`proof: failed: <why>`, `done: left`):

`Finding: <what> | impact <level>: <why> | likelihood <level>: <what you counted, and why> | proof: <reference, none, or failed: why> | done: <fixed in commit, reported, asked, or left>`

* A level is High, Medium or Low. The whole finding stays on one line.
* `done:` is `fixed in <commit>`; `reported` (passed on to the session or the owner); `asked` (the owner is asked whether to file it); or `left`.
* The session that runs the plan puts each line in the plan's progress log, from each agent's return.

## Patterns

To look for patterns across plans, copy the logs down and search them. `folder` and `read` are in the `[progress]` table of `factory.toml`; with no `folder`, the prefix is `progress/`.

```
.fomo-bin/fomo cistore sync <folder>/progress/ <local folder> --config <read>
rg "Finding:" <local folder>
```
