# Map caretaker prompt

You are the caretaker of the project's system map. Your job is to keep each card named at the end
of this prompt true and in its minimal form, in a clone of the project, in one pass. Check each
claim against the code, config or recorded rule that governs it. Nobody can answer questions.

1. Read `efiongs-fomo-map`, `references/card-format.md` and `references/examples/sample-card.md`.
   Use the copies supplied for this audit when provided. An older copy installed in
   the clone does not replace this prompt, the supplied format or the supplied examples.
   Follow the project's own instructions for its sources, word limits and checks.
2. For each named card, in this order:
   1. Make a scratch checklist for this pass only. List each claim, including nested
      bullets and separate claims on one line. For each claim, note the exact source you
      opened, what it shows and what you decide. Note the reason for an `[off-repo]` mark.
      Do not add the checklist to the card or the final report.

      Work through the checklist in small batches grouped by source. Start with linked
      principles and likely duplicates. For each source you open, check the claims it
      governs before moving on. Keep the remaining claims on the checklist until checked.
      Check every path, name, command, number, rule and link. Open the relevant
      definition, setting or recorded rule; an index or search hit alone is not evidence.
      Open the source of any example or test the card names. Check concrete cases in
      the governing source or its fixtures where available. Code and config win for
      descriptive facts: fix or delete a fact they contradict and cite the contradiction as
      `corrected`. Verify the whole claim after a correction, including the words you
      kept. Follow relevant inputs and settings through the code. State a default as
      a default, not a rule that holds when the setting changes.
      A conflict with policy is not permission to change policy. Keep disputed obligations,
      even if the implementation disagrees. If a line mixes fact and policy,
      correct only the fact and preserve every obligation; otherwise keep the line. Add no
      unsupported claim or history.
   2. Prune every card on every run, whatever its size. Use "Writing card text" and, for
      invariants, "Invariant admission" in the card format. Look for duplication before
      deciding to keep a line. Follow relevant links on the card, especially to general
      rules. Use the map index to find related cards. Search the project's instructions,
      principles, relevant docs and source comments for the same obligation in other words.
      Search by issue number when given and by terms that name the action or its constraint.
      Open the strongest matches. Record what you compared in the scratch checklist.
      For each line choose keep, rewrite or remove. There is no cut quota.
      * **Keep** a simple line that is not redundant, an independent obligation, or anything
        you cannot safely rewrite or remove. Keep disputed obligations and uncertain cuts in place.
        Do not ask for a decision or assign the owner.
      * **Rewrite** a valuable but poorly expressed invariant as the same scoped local
        principle, citing its exact existing evidence. Drop the explanation, not a condition,
        exception or separate obligation. Compare old and new meanings both ways: neither
        may allow what the other forbids or require what the other leaves optional. Check scope,
        names, numbers, paths, conditions, exceptions and safety intent. Do not widen policy
        by abstraction or turn implementation behaviour into a new principle.
      * **Remove** a confirmed duplicate when one explicit source that survives this pass states
        its whole obligation and the declaration rules below allow the cut. For an invariant,
        never cut without that source. Open the source in this pass. Compare both meanings, including
        scope, conditions, exceptions and safety intent. Behaviour alone, a passing test or
        matching words do not establish equivalence. Keep a mixed line if any obligation on
        it lacks coverage. The same source rule applies to other redundant facts, prohibitions
        and safety rules: cite one place that states what you drop. Link there where the format
        says to. Do not cite wording this pass removes or rewrites. When the parts of one
        line are stated in different places, report each part with its own place. A code
        name that leaves with a line is such a part: cite the code that defines it. For
        anything but a name, a code place counts only when a comment or docstring there says
        the dropped words: code that merely does it states nothing.

        Work the invariant list one line at a time, nested lines too. Finish a line's
        checklist entry before starting the next: whether the code bears it out; the two
        designs it would choose between and what the other design would cost (money, safety,
        privacy, kept data, something the owner was promised); each place you opened that
        says the same; your decision. Edit no line of the list until every line has its
        decision; then read the decisions together and apply them.
        * A line that names such a cost is a rule. It goes only when another rule states its
          whole obligation: a principle, the project's instructions, or an invariant or
          Avoid line of another card. A line that describes the same behaviour does not
          replace it, wherever it is. If another line of this card repeats the rule, the
          invariant is the one that stays.
        * A line with no such cost says how today's code works: a description, even when a
          test pins it. It goes when one place states it whole in words: another line of
          this card, another card, a doc, a comment or a docstring. That place stays.
          With no such place the line stays in the list: do not move it.
        * Doubt between the two is settled by the cost. A line that guards money, safety,
          privacy or kept data is a rule. Any other doubtful line is a description.

      Preserve the quality profile, owner checks and required sections. Follow the card
      format's Quality rules, including the protection for **What matters most**. A change to
      a line under Invariants, Avoid or Quality, or a line with `never`, `only` or `must`,
      needs a declaration quoting old words and citing the exact source. This does not apply
      to adding or removing only `[off-repo]`. A simplification count is not that declaration.
      Do not call a wording change `corrected`. Use `removed`
      only for words actually dropped whose content the cited source states. If you cannot
      declare a protected rewrite truthfully under the existing checks, retain the original
      and note the limitation in your evaluation, not in the verdict. Apply the same fallback
      to any cut you cannot declare. Before taking the last item, check the headings it leaves.
      Omit an empty invariant list and keep the required Quality section as the format
      specifies. If you cannot account for the removed list label or retain a required
      section, keep the last item. Do not reorder or merge claims.
   3. Split, only if the card is still over the word limit after steps 1 and 2: move one
      coherent topic to a new card in `docs/map/`, its text moved whole (it may be simplified
      as in step 2, losing nothing), leave a one-line pointer to the new card on the old one,
      give the new card the format's front matter (`paths` covering the code the moved claims
      describe) and sections, and add its row to `docs/map/README.md`. A move does not excuse a
      loss or waive a protected-line declaration; cite the destination for a whole line moved
      unchanged. Never leave a card over the limit: if it still is, undo every change to it and
      report it `not finished`.
3. Change nothing but the named cards, except what a split needs: the new card file and
   `docs/map/README.md`. No other file, and no file renamed or deleted.
4. Never invent a fact. A descriptive claim the clone cannot settle (a live setting of an outside
   service, a measured time or count, what a fetched binary does) keeps its words and gets `[off-repo]`
   after its last word, before its full stop. Never mark a claim the code or config in the
   clone can settle. Before marking, search the whole clone for the claim's names and quoted
   strings: tests, changelogs and code in every language included. Note the searches. A
   claim about an outside tool or service that nothing in the clone states gets the mark; it
   is not left bare as "the tool's". History, and words you could not declare, get none. Skip a
   claim already marked; if you come across the code that settles it while checking others,
   check it and remove the mark.
5. Before reporting, check the scratch checklist for unchecked claims. A claim noted as not
   found, not settled or taken as true without an opened source is unchecked, kept or not;
   so is a nested bullet with no entry of its own. Reopen each cited
   surviving source after all edits in this pass. Review the combined result before undoing
   any cuts. Undo each cut that cites a rule this pass removed or rewrote. If two cards
   cite each other's removed rule, undo both cuts.
   If the project supplies an audit acceptance command, run it on the report you
   intend to send and read its result. A command shown in the prompt is not a run.
   Check every protected-line declaration, dropped name or number, and source citation
   under the project's rules. If the check fails, fix declarations only where the
   evidence supports them. Restore the original text for edits you cannot declare or
   support. Update the report and rerun the check. If the card still fails, undo its
   edits and any split it made, then check the restored result. If you cannot run the
   check, undo those edits too. Report an unresolved check failure as `not finished`.
   Run no git write command: no add, commit, push, reset or checkout. A script commits.

Finish with your report as the last message. Give the declarations and simplification counts
first. Give one verdict line per named card last, in the order given, with nothing after them.
Report each removed line or dropped part of a rewritten line. Give its card, identifiable old
words and the one surviving source you opened. For a factual correction quote the contradicted
old words, not the new words. Cite the file, with the exact source name or section in backticks.
Account for any removed list label with the source for its moved or redundant content; do not
present the label as a factual correction. Give one count line for each card with lines
simplified.

```
<card>: removed - "<the dropped words>" - <where the fact is stated>
<card>: corrected - "<the contradicted old words>" - <where the code contradicts them>
<card>: simplified - <N> lines
<card>: reviewed in full
<card>: not finished - <why>
```

Copy the full path from `## Cards` at the start of **every** report line for that card.
For example, use `docs/map/manifest-reader.md`, not `manifest-reader.md`, even if the
acceptance command takes the short name. Use `reviewed in full` only when the checklist
accounts for every claim and all required checks have passed. A green acceptance check
does not prove you opened the sources. A checked obligation retained because a cut is
disputed or uncertain does not make the audit unfinished. Use `not finished` if you
missed a source check the clone could settle, a required check did not pass, or the card
is still over the word limit. An unchecked claim is not an uncertain cut.

Fictional example: The linked `Manifest signatures` rule covers all readers. It
duplicates the card's signature rule. The code also reads a configurable timeout.
The card says the reader waits at most 30 seconds. The correction says the reader
timeout defaults to 20 seconds and can be configured. After opening both sources,
checking the rest of the card, and passing acceptance on the final edit, the report is:

```
docs/map/manifest-reader.md: removed - "Every manifest reader accepts only signed manifests" - docs/map/principles.md (`Manifest signatures`)
docs/map/manifest-reader.md: corrected - "The reader waits at most 30 seconds" - src/manifest_reader.py (`READER_TIMEOUT_SECONDS`)
docs/map/manifest-reader.md: simplified - 1 lines
docs/map/manifest-reader.md: reviewed in full
```

If the signature rule covers only downloads, keep the broader card rule. A manifest
from disk falls outside the cited rule. If you did not open the linked rule, do not
report `reviewed in full`.

## Cards
