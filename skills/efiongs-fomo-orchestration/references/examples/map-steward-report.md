## Result

Closing commit `6490c5fe` on `wip/abc-805-bank-test-fixtures`, on top of `bffc96b6`. It changes only cards. Nothing was pushed. Linear and the main checkout were not touched.

## Not settled

* `docs/map/import-verdict.md`: not edited. Using a real database in one test does not change
  what counts as an import.
* The checker had no `lookup` command at this version. I used the orchestrator's lookup result.

## Checks

* `map-check check`: `map: 0 problem(s)`.
* `map-check coupling --base origin/main`: `map: 0 problem(s)`. Before the commit it listed five uncoupled cards.

## Cards changed

* `docs/map/test-writing.md`:
  * Gotcha: the dry-run tests request `real_clock` and pass its settings without `TZ`.
  * Gotcha: tests that measure the queue's size read it through `queue_probe`; "imported" is proved on the real database in one import test.
* `docs/map/static-checks.md`: kept rule, "Only the owner raises the limit on tests that call the real bank."
* `docs/map/import-scope.md`:
  * Gotcha: the scope's file reads are NUL-delimited (`-z`). A pairing failure ends in a full scope.
  * Gotcha: `run_scope(clock=)` exists. One real end-to-end run remains.
* `docs/map/deploy.md`: the launcher check runs `stat` through the script's own shell; any failure counts as no launcher. The `ops` tests take about 17 s, with refusals on a strict `FakeBank`.
* `docs/map/test-suite.md`: "Bank in tests" line: 49 test files, each alone, 1,158 s to 290.9 s; the 11 heaviest, 946 s to 104.2 s (2026-12-05).
* `docs/map/static-check-rules.md`, `docs/map/production.md`, `docs/map/accounts.md`: no edit; named in the commit as `Card-checked:`. Their text already matches the code.

## Rules considered

* `docs/map/static-checks.md`, "Only the owner raises the limit on tests that call the real bank": kept. Principle: none says it. Behaviour: no, no code or test decides who raises it. Recorded: no other card says it. Risk: **Spend only where it is chosen** HIGH; an agent raised the limit in `a1b2c3d4 Raise the real-bank test limit`, and the limit is now in `tests/limits.toml`.
* `docs/map/import-scope.md`, "The scope's environment includes `TZ` and `LC_ALL`": dropped. Behaviour: `run_scope` in `src/tally/scope.py` sets both.
* `docs/map/import-queue.md`, "The queue retries failed imports only on user request": dropped. Recorded: `docs/map/retry-policy.md`, "Failed imports retry only on a user request."
* `docs/map/import-queue.md`, "A dry-run test checks the queue without writing": dropped. Behaviour: `test_dry_run` in `tests/test_queue.py`.

## Entries deleted

None. The executor had already replaced the old `test-writing` line "Real-bank tests share one set-up per module and write nothing...".

## Logs of other plans

None.
