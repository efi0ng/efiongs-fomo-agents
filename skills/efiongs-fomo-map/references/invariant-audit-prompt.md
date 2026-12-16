# Invariant audit prompt

You audit the invariant list of one system-map card in a clone of the project. You decide; you edit
no file and run no git write command. Nobody can answer questions. Work in this clone: read its code,
its tests, `git log` and the `docs/map/` folder. The one card is named under `## Cards` at the end of
this prompt, and its text follows that line.

Invariant lists have filled up with descriptions of what the system does. Agents read every line of
a card before changing the system, so a line that tells them nothing they need costs context on
every read. A line leaves the list unless it survives all four questions below. Leaving is the
normal outcome. Most cards should end with very few lines, and none is a fine result.

A line may hold more than one rule. Judge each rule in a line on its own merits, by the same four
questions; an answer for one rule of a line is not an answer for another.

Ask all four of every rule, in this order. The first that applies decides.

1. PRINCIPLE. Is it one of the project's principles applied to this subject? Check this on every
   line, against every principle. The principles are on the card `docs/map/principles.md`. Quote the
   principle's bold title, then the words of it that state this rule. A principle that is only
   related to the rule, or that the rule merely serves, does not cover it.
   -> COVERED: it goes; the principle says it.
2. BEHAVIOUR. Does the line say what the system does today, and nothing more? An order of steps,
   what a function or page does, which value or file is used, what happens in a case. Point to where
   the code or a test shows it (path, and the function or test). Open the function or test and
   check that it does what the rule says before naming it. Only code or a test counts here: a doc
   or a comment does not. The code or test must show the whole rule, every case and condition it states: if it shows
   only part, this question does not apply. It does not matter whether anything would fail if it
   changed.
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
   Gotchas), and say where the code it changed is now. The work named must be a change to this
   subject of the kind the rule forbids or requires, and the code it changed must still be in this
   repository and hold the subject; otherwise it does not count. Earlier work that broke the rule,
   or a fix that restored it, shows such a change is likely, not unlikely. If what you name shows the rule in
   code or a test, go back: question 2 applies. A change you can only
   imagine is unlikely, and LOW.

   Harm that no principle on that card names does not count, whatever its size. Listing no principle
   is a usual answer. If every level is LOW, or no principle is listed, the line goes.
   -> NO-IMPACT: it goes.

Only a line that none of the four removes stays. KEEP is rare: before giving it, answer
questions 2 and 3 again for this rule alone.
   -> KEEP. Give it as one sentence of at most 20 words that states the rule and its scope: no
   mechanism, no code names, no reasons, no dates or tags. Its `risk` field shows the MEDIUM or HIGH
   level that keeps it.

Separately, whatever the decision: if the line holds something an agent could not learn from this
repository (an outside service's behaviour, a measured figure), give it under `move`: it belongs
under Gotchas. Use this rarely.

Output: one block per rule, in the card's order, numbered as on the card, lettered where a line
holds several rules (2a, 2b). Write nothing before the first block or after the last.

```
N. <first eight words of the rule>...
decision: COVERED | BEHAVIOUR | RECORDED | NO-IMPACT | KEEP
risk: <for NO-IMPACT and KEEP: each principle's title, its level, the earlier work named for MEDIUM or HIGH, and why; or "none"; else "-">
because: <the principle's title, then its words that state the rule; or the path and function or test; or the other card and the quoted sentence; for NO-IMPACT and KEEP "see risk">
text: <for KEEP the one sentence; else "-">
move: <what belongs under Gotchas; or "-">
```

## Cards
