# Card format

A card is `docs/map/<name>.md`: short, one subject, kebab-case name. It starts with front matter,
then these sections in this order, with these exact headings, then any optional sections the
project has switched on (below). No section is empty: where there is nothing to say it says
"None known".

```
---
paths:
  - src/payments
  - docs/payments.md
---
# <Subject>

## What it is
## Runs on
## Used by
## Touches
## Gotchas
## Avoid           (optional: only when the project switches it on)
## Removed
## Quality        (optional: only when the project switches it on)
```

Standing decisions is retired: nothing is written in it. `map-check` 1.4.0 or later (suite v0.20261202.1) accepts a card without it, and still accepts it right before Gotchas on older cards; an older `map-check` requires it.

A card is short and holds only what the code cannot tell an agent. How to write it is under
"Writing card text" below; read that, and its example, before writing any card text.

* `paths`: repo-relative files or folders that hold the code or config the card describes. Each
  must exist. The submit rule watches them: a branch that changes a file under them changes the
  card. A branch that leaves a card unedited names it in a commit message instead, with a line
  `Card-checked: docs/map/<card>.md`.
  A folder every plan adds a file to (change files) stays out of `paths`, or every plan would have to change that card.
* **What it is**, **Runs on**, **Used by**, **Touches**: what the subject is, where it runs, what
  uses it and what it uses. What it is names the parts and what each does for its user, one line
  each, pointing at the source file, route or command.
* **Gotchas**: traps the code cannot show: ones that span files, or only show at run time. A trap
  at one place in the code is a comment there instead.
* **Removed**: removed code, files or tools an agent may still meet in old docs or history, and
  where they went. "Don't bring it back" belongs in Avoid. With none: "None known".
* `map-check` does not read `docs/map/removed.md` as a card.

## Optional sections

A project switches optional sections on in `docs/map/map.toml`:

```
sections = ["quality"]
```

Names are double-quoted; `#` comments and blank lines are allowed. No file, an empty file or
`sections = []` means none. Switched-on sections take fixed slots on every card, whatever the
order in the file: Avoid after Gotchas, Quality after Removed. A card with a section that is not switched
on fails with the usual "has the sections ..." message. A bad `map.toml` is a `check` problem
(unknown section or key, a section named twice, a line that is not `sections = [...]`).
Avoid needs `map-check` 1.3.0 or later (suite v0.20261202.0): an older `map-check` rejects
`"avoid"` in `map.toml` as an unknown section. A known optional section that is switched off
fails the card with the wrong-sections message.

* **Avoid**: what not to do here on purpose, one bullet each, worded as a rule an agent can
  apply. The short-reason rule under [Writing card text](#writing-card-text) applies here too.
  Where a project has not switched Avoid on, such a rule goes in Gotchas as a line starting `Avoid:`.
* **Quality**: what matters most about the subject, its invariants, the kinds of evidence a change
  to it needs, and what only the owner can check. Use [Invariant admission](#invariant-admission).
  The **What matters most** line ranks the quality
  profile's attributes for this subject: it is never dropped or reworded to say less, and a card split from one
  that has it carries the part that applies.

Two values stand for "nothing written": "Not assessed" (nobody has looked) and "None known"
(someone looked and found nothing special). Blank lines and HTML comments count as empty; any
other line, a `###` sub-heading included, is content. `check` reports an empty section on any
card, whatever the switch.

## Invariant admission

Invariant lists fill up with descriptions of what the system does. Agents read every line of a
card before changing the system, so a line that tells them nothing they need costs context on
every read. A line leaves the list unless it survives all four questions below. Leaving is the
normal outcome: most cards should end with very few lines, and none is a fine result.

A line may hold more than one rule. Judge each rule in a line on its own merits, by the same four
questions; an answer for one rule of a line is not an answer for another. For a rule a branch adds,
the branch's own commits count as work already done.

Ask all four of every rule, in this order. The first that applies decides.

1. **Principle.** Is it one of the project's principles (its principles card) applied to this
   subject? Check every principle; quote the principle's bold title. If so, the rule goes: the
   principle says it.
2. **Behaviour.** Does the line say what the system does today, and nothing more: an order of
   steps, what a function or page does, which value or file is used, what happens in a case? Point
   to where the code or a test shows it (path, and the function or test). Open the function or test
   and check that it does what the rule says before naming it. Only code or a test counts here:
   a doc or a comment does not. It does not matter whether anything would fail if it changed. If
   so, the rule goes: the code says it.
3. **Recorded.** Is the rule stated on another system card, a file under the map folder other
   than this card? Name the card and quote the sentence that states it. Nothing else counts as a
   record: not another part of this card, not the project's instructions, not a doc outside the
   map folder, not a comment. If so, the rule goes: that card says it.
4. **Risk.** For a rule the first three leave, estimate the risk of removing it. List each
   principle on the principles card that an agent changing this subject without the rule could
   break, by its bold title, and give each a level with a few words of why:
   * HIGH: a change let through by removing the rule, similar to work already done on this
     subject, breaks the principle outright.
   * MEDIUM: such a change works against the principle.
   * LOW: such a change is unlikely, or only lightly touches the principle.

   A change counts as likely only when it is similar to work already done: name that earlier
   work (a commit from `git log --oneline -- <the subject's paths>`, or an entry under the card's
   Removed or Gotchas) and say where the code it changed is now. Earlier work on code that has
   since left this repository does not count. A change you can only imagine is unlikely, and LOW.
   Harm that no principle on that card names does not count, whatever its size. Listing no
   principle is a usual answer. If every level is LOW, or no principle is listed, the rule goes.

Only a rule that none of the four removes stays. Write it as one sentence of at most 20 words
that states the rule and its scope: no mechanism, no code names, no reasons, no dates, tags or
issue keys. Keep binding conditions and exceptions. Keep the reasons and evidence in history, not
on the card. Do not move rejected detail into Gotchas or Avoid.

Separately, whatever the decision: if a line holds something an agent could not learn from this
repository (an outside service's behaviour, a measured figure), it belongs under Gotchas. Use
this rarely.

* Put each rule in a direct sub-bullet of `* **Invariants:**` under `## Quality`. The extractor
  treats deeper bullets as separate rules and indented continuations as part of the preceding
  rule. Keep assessment text outside the list. With no rules, omit the list. If the enabled
  Quality section would otherwise be empty, put `Not assessed` or `None known` on its own
  unindented line below the heading.
* A new or changed invariant reaches the default branch only after the owner sees it in the pull
  request. No agent removes or loosens an invariant to get its own change through. The one exception
  is a project's map caretaker, once `map-check` has verified the decision (owner, 2026-12-21);
  for a rewritten (KEEP) line that check is of its form and principles, not its meaning.

Fictional import queue, before: “After a failed import, the queue retries only on user request
because an automatic retry could repeat a ledger write.”

After: “The import queue retries failed imports only on user request.” Check the same cases
against both wordings:

* Failed import, no request: both forbid the retry, even after a worker redesign.
* Failed import, user request: neither forbids the retry or makes it mandatory.
* Held import, no request: neither sets a rule for this case. Dropping “failed” would forbid it.

The reason stays in the decision record. If the original also bars writes to the ledger on
retry, that is a separate obligation, not a reason to drop.

Fictional unassessed Quality section, with no invariant to extract:

```markdown
## Quality
Not assessed
```

## Writing card text

Before writing or rewriting a card, read the example in `examples/`: `sample-card.md`, a complete
card for a service with paths, a workflow, gotchas and invariants, written for an invented project.

* Readers: an agent about to change this part, and the owner checking it. Describe behaviour, not
  implementation: what each part does in a line, and where its code is. The agent reads the code
  when it needs more; text that repeats the code goes stale first.
* Keep only what the code cannot tell: what each part is for, what not to do, traps that span
  files or show only at run time, and the invariants.
* One rule per bullet. Outside the invariant list, nest bullets where they help a person read.
* Issue numbers only, where something was introduced (never on an invariant). No dates, no "owner"/"agent" tags, no
  evidence (run ids, timings, counts), no history, no deliberation or trade-off notes, no test file
  names: git history and the issues keep them.
* `[off-repo]` after a claim (before its full stop) means the map caretaker could not check it against
  the repository (live setting, measured number, fetched binary's behaviour). Only the map caretaker
  adds or removes it. It is not a link.
* Outside principles and invariants, use a short reason only where an agent would otherwise
  misapply the rule. For principles and invariants, state the rule and its scope without a reason.
* Before keeping a line (for an invariant, see [Invariant admission](#invariant-admission) alone), ask whether it is already said by the code itself, a comment or docstring
  in it, a skill or agent text, the project's instructions or a card that fits it better (a sibling
  whose subject it is, or a general card such as principles or interface). If so, drop the line or
  link there. If this card is its best home, keep it here and make the other card link to it.
  A prohibition or safety rule stays on the card unless it is written out elsewhere: code that
  merely behaves that way is not enough. An invariant is not judged here: a comment, agent text
  or the project's instructions are no record for one.
* Another subject's detail goes on its card (check it is there; add it there, short) and this card
  links to it. Link to an existing general design rule on the project's principles or interface card.
* A fault or bug found while writing is not card text: it is a finding (`efiongs-fomo-quality/references/findings.md`).
* A card written through a string literal or heredoc can lose a backslash (`\v` becomes a vertical tab), and `map-check` passes it. The same happens to any path written through a tool that reads backslash escapes. Write literal backslashes and find stray control characters with `git grep -nP` over the cards.
* A replaced rule is rewritten in place; the old text goes (git history keeps it).

## What a card may say

A card describes today's system and records rules in force. An undecided
question lives only in its issue: the issue may point to the card, the card never points to the
issue. The branch that acts on a decision updates the card; when the answer is "no change", the card
is already right. A recorded fact that names an issue (a follow-up field in a file, evidence) is not
an undecided question. No check enforces this rule; map-check refuses only a kept invariant line over 20 words, of more than one sentence, or with an issue key. The steward and the challenger's card review cover the rest.

## The index

`docs/map/README.md` links every card, grouped by kind (the project chooses the groups), with one
line each. Every card is in the index and every index link is a card. Links between cards are
relative (`[name](name.md)`) and must exist.

## Project-specific checks

The shared check covers only the format above. A project's own rules (what must be on a card,
such as every module or page) are its own checks, run after the shared one; they read cards from
`.fomo-bin/fomo map-check cards --json`.

## Changing the format

A new or renamed section or front-matter field is a format change and the owner's to approve. A
new required section breaks every opted-in project's cards when it installs the next package; an optional one
breaks none that leave it off.
