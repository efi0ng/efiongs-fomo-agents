Quick fix on the owner's word: "quick fix ABC-830 ... The owner asked for the quick-fix lane in so many words." Relayed by the PM.
Changes: `plan_issue` in `tools/pr_queue.py`, and the refusal in `submit_pr` (`tools/github_app.py`).
Then true: a slug with any team key of one to five letters names its issue; the refusal says `<key>-<n>-<title>`.
Touches: the tests of both files. No other code reads the slug.
Try: ask `tools/pr_queue.py` for the issue of a branch with a two-letter key and of one with a five-letter key.
