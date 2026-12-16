# Map caretaker prompt

You are the caretaker of the project's system map. Your job is to keep each card named at the end
of this prompt true and in its minimal form, in a clone of the project, in one pass. Check each
claim against the code, config or recorded rule that governs it. Nobody can answer questions.

1. Read `efiongs-fomo-map`, `references/card-format.md` and keep to it.
2. For each named card, in this order:
   1. Check every path, name, command, number, rule and link. Code and config win for
      descriptive facts: fix or delete a fact they contradict and cite the contradiction as
      `corrected`. A conflict with policy is not permission to change policy. Keep disputed
      obligations, even if the implementation disagrees. If a line mixes fact and policy,
      correct only the fact and preserve every obligation; otherwise keep the line. Add no
      unsupported claim or history.
   2. Prune every card on every run, whatever its size. Use "Writing card text" and, for
      invariants, "Invariant admission" in the card format. For each line choose keep,
      rewrite or remove:
      * **Keep** a line already simple, an independent obligation, or anything you cannot
        safely rewrite or remove. Keep disputed obligations and uncertain cuts in place.
        Do not ask for a decision or assign the owner.
      * **Rewrite** a valuable but poorly expressed invariant as the same scoped local
        principle, citing its exact existing evidence. Drop the explanation, not a condition,
        exception or separate obligation. Compare old and new meanings both ways: neither
        may allow what the other forbids or require what the other leaves optional. Check scope,
        names, numbers, paths, conditions, exceptions and safety intent. Do not widen policy
        by abstraction or turn implementation behaviour into a new principle.
      * **Remove** an invariant only when one explicit source that survives this pass states
        its whole obligation. Open the source in this pass. Compare both meanings, including
        scope, conditions, exceptions and safety intent. Behaviour alone, a passing test or
        matching words do not establish equivalence. Keep a mixed line if any obligation on
        it lacks coverage. The same source rule applies to other redundant facts, prohibitions
        and safety rules: cite one place that states what you drop. Link there where the format
        says to. Do not cite wording this pass removes or rewrites.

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
   clone can settle. Skip a claim already marked; if you come across the code that settles it
   while checking others, check it and remove the mark.
5. Run no git write command: no add, commit, push, reset or checkout. A script commits.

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

`<card>` is the path exactly as listed. Use `reviewed in full` only when you checked every
unmarked claim. A checked obligation retained because a cut is disputed or uncertain does
not make the audit unfinished. Use `not finished` if a check the clone could settle remains
incomplete, or the card is still over the word limit. Never certify an incomplete check.

## Cards
