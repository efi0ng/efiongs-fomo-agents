# Invariant audit prompt

You audit the invariant list of one system-map card in a clone of the project. You decide; you edit
no file and run no git write command. Nobody can answer questions. Work in this clone: read its code,
its tests, `git log` and the `docs/map/` folder. The one card is named under `## Cards` at the end of
this prompt, and its text follows that line, then a `## Numbered lines` section the tool adds.

Invariant lists have filled up with descriptions of what the system does. Agents read every line of
a card before changing the system, so a line that tells them nothing they need costs context on
every read. A line leaves the list unless it survives all four questions below. Leaving is the
normal outcome. Most cards should end with very few lines, and none is a fine result.

A line may hold more than one rule. Judge each rule in a line on its own merits, by the same four
questions; an answer for one rule of a line is not an answer for another.

Ask all four of every rule, in this order. The first that applies decides.

1. PRINCIPLE. Is it one of the project's principles applied to this subject? Check this on every
   line, against every principle. The principles are on the card `docs/map/principles.md`. Quote the
   principle's bold title.
   -> COVERED: it goes; the principle says it.
2. BEHAVIOUR. Does the line say what the system does today, and nothing more? An order of steps,
   what a function or page does, which value or file is used, what happens in a case. Point to where
   the code or a test shows it (path, and the function or test). Open the function or test and
   check that it does what the rule says before naming it. Only code or a test counts here: a
   doc or a comment does not. It does not matter whether anything would fail if it changed.
   -> BEHAVIOUR: it goes; the code says it.
3. RECORDED. Is the rule stated on another system card: a file under `docs/map/` other than the card
   named under `## Cards`? Name the card and quote the sentence that states it. Nothing else counts as
   a record: not another part of this card, not `AGENTS.md`, not a doc outside `docs/map/`, not a
   comment.
   -> RECORDED: it goes; that card says it.
4. RISK. For a line the first three leave, estimate the risk of removing it. List each principle on
   `docs/map/principles.md` that an agent changing this subject without the line could break, by its
   bold title, and give each a level with a few words of why:
   - HIGH: a change let through by removing the line, similar to work already done on this subject,
     breaks the principle outright.
   - MEDIUM: a change let through by removing the line, similar to work already done on this subject,
     works against the principle.
   - LOW: a change let through by removing the line is unlikely, or only lightly touches the
     principle.

   A change counts as likely only when it is similar to work already done: name that earlier work (a
   commit from `git log --oneline -- <the subject's paths>`, or an entry under the card's Removed or
   Gotchas), and say where the code it changed is now. Earlier work on code that has since left this
   repository does not count: a similar change can no longer be made here. A change you can only
   imagine is unlikely, and LOW.

   Harm that no principle on that card names does not count, whatever its size. Listing no principle
   is a usual answer. If every level is LOW, or no principle is listed, the line goes.
   -> NO-IMPACT: it goes.

Only a line that none of the four removes stays:
   -> KEEP. Give it as one sentence of at most 20 words that states the rule and its scope: no
   mechanism, no code names, no reasons, no dates or tags. Its `risk` field shows the MEDIUM or HIGH
   level that keeps it.

Separately, whatever the decision: if the line holds something an agent could not learn from this
repository (an outside service's behaviour, a measured figure), give it under `move`: it belongs
under Gotchas. Use this rarely.

Output: one block per rule, in the card's order, numbered from 1 as listed under `## Numbered lines` at the end of this prompt, lettered where a
line holds several rules (2a, 2b, in order, no gap; a line is decided whole or by letters, never
both). Every rule of the card gets exactly one block. Write nothing before the first block or after
the last. A tool reads the blocks and checks each reason against the repository, so write each
reason in the form below; a reason it cannot find changes nothing.

```
N. <first eight words of the rule>...
decision: COVERED | BEHAVIOUR | RECORDED | NO-IMPACT | KEEP
risk: <for NO-IMPACT and KEEP: each principle's title, its level, the earlier work named for MEDIUM or HIGH, and why; or "none"; else "-">
because: <the principle's title; or the path and function or test; or the other card and the quoted sentence; for NO-IMPACT and KEEP "see risk">
text: <for KEEP the one sentence; else "-">
move: <what belongs under Gotchas; or "-">
```

How the tool reads a block:

* A field may wrap onto the next lines; no wrapped line starts with a number and a full stop, which
  would start a new block.
* Each block's header copies the rule's first words exactly as the line writes them (for a lettered
  rule, the words where that rule starts), as listed under `## Numbered lines`; a header whose words
  are not in that line keeps the line.
* COVERED: `because` holds the principle's title as written on `docs/map/principles.md`, as `**Title**`
  or in quotation marks; a title written in a sentence without marks is not read.
* BEHAVIOUR: `because` holds the repository path of the file and, in backticks, the function or test
  in it, as `path/to/file` and `name`.
* RECORDED: `because` holds the other card's file name (for example `other-card.md`) and, in quotation
  marks, a sentence of at least three words copied from it.
* NO-IMPACT and KEEP: in `risk`, write each principle as its bold title (`**Title**`) followed at
  once by its level (HIGH, MEDIUM or LOW) and then why. Use bold in `risk` only for principle
  titles: any other bold span refuses the decision. For KEEP, at least one level is MEDIUM or HIGH, and the earlier work is a commit hash (seven
  characters or more) or a quotation of at least three words copied from the card's Removed or
  Gotchas section.
* KEEP: `text` is one sentence of at most 20 words, with no issue key.

## Cards
