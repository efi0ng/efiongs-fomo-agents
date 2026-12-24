MINOR
The skills now state rules that a project's own instructions carried before; a project can drop its copy.

* Shipping: remove the plan's worktree and branch as soon as the plan lands, without waiting for a release or deploy; check the branch is merged and the tree clean first; `branch -d` and `worktree remove`, never `--force` or `-D`; on a dev pod the session ends at submit. A submitted plan stays In Review until it lands or the owner drops it.
* Shipping: a red that merging the default branch clears is the branch's to fix; a known-flaky list never replaces fixing a cause; read the review before declaring a plan done; take the landing commit from first-parent history.
* Orchestration: push the branch when a step is complete, before setting it Done; a new suggestion becomes an issue, not a wider executor scope; resuming from a fetched branch or after a failed landing; a pod that lacks what a step needs pushes, stops and reports; run submit and the tests from the plan's own worktree.
* Refinement: search by the subject's own words; a plan that adds a paid GitHub job names it and why it is worth its cost; steps end in a runnable result where practical.
* Conventions: the app login cannot create labels; a `Relates to` trailer; run a background watch's command once in the foreground first; a fetched branch is not verified; Linear rules stay in the skills.
* Writing: never invent data; sizes are evidence only; no check enforces the shapes; a return is cut until the next cut loses something its reader uses.
* Quality, map, PM and quick fix: a compile alone is no verification; a frontend change is checked by screenshot; change-file folders stay out of a card's `paths`; a card can lose a backslash when written through a heredoc; the owner's word to start a quick fix needs no second question.
* Docs: `rg` and `fd` are machine tools; the project keeps a pointer to `AGENTS.md` in its worktrees folder; a short recipe for trialling a skill headless.
