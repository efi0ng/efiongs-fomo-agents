1. Summary: Submit runs the checks first
   **Submit already runs the static checks, so Step 4's dry run cannot open its PR and the "first submission" figures read near zero.**
   - Cost if left: the measurement the owner asked for is empty.
   - Change: count the submit refusals in the session logs as first-submission findings.
   - Evidence:
     - `tools/submit.py:42-50` (runs the static checks)
     - `tools/merge.py:153-165`
     - decisions 31, 36, 38
   - Ratings: impact High: the owner gets no measurement, so the plan's purpose fails | likelihood High: every first submission runs the checks.
2. Summary: Harness permissions skew the comparison
   **Permissions differ by harness, so the runs would mostly compare each harness's defaults.**
   - Cost if left: a Claude run stops at a prompt and ends after 15 minutes.
   - Change: Step 3 sets one allow list for every harness before any paid run.
   - Evidence:
     - the project's Claude Code settings file (4 allow rules)
     - `opencode.json` (deny only)
     - decision 35
   - Ratings: impact Medium: the spend buys a comparison the owner cannot use | likelihood High: every run meets these permissions.
   - Not checked: the mode the terminal manager starts Claude in.
3. Summary: Base never checked, carries pilot code
   **The base of all nine runs is never put through the static checks, and it carries the pilot code.**
   - Cost if left: every run can start red for a reason that is not its own.
   - Change: require the base commit green before renting in Step 5.
   - Evidence:
     - `tools/static_checks/runner.py:1-3`
     - decision 17
   - Ratings: impact High: a red base breaks the reliability of every run | likelihood Medium: one thing, pilot code that fails a static check, which is known to happen in normal use.

Not checked: none.

Findings left out:
- Finding: the nine runs may not finish inside the one rented hour | impact Medium: a second paid hour | likelihood Low: it would need much slower runs than the pilot's | proof: none | done: left
