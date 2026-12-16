---
paths:
  - src/tally/importer
  - src/tally/import_cli.py
  - src/tally/templates/import.jinja
  - scripts/import_worker.sh
  - docs/importer-api.md
---
# The import queue (and `import_cli`)

## What it is
The one program that writes bank statements into the ledger: it takes uploaded files one at a time, and between imports it makes the nightly backup and runs the daily consistency check.

* `src/tally/importer` (`python -m tally.importer start|stop|status`): the importer. The loop is `loop.iteration`; which file goes next is `queue.choose`.
* `src/tally/import_cli.py` (`import_cli add FILE`, `list`, `retry ID`): adds, lists and retries imports by hand.
* The import page (`/import`, `templates/import.jinja`): shows the queue with each file's state: waiting, running, held, failed, done.
* Each pass of the loop:
  * imports the next waiting file with the [import worker](import-worker.md) on exactly the uploaded bytes, and records the result on the file's row (`queue.result_note`);
  * starts a held file again when its blocker is gone ([rate limits](rate-limits.md));
  * runs the consistency check once a day; a red run opens or comments on one Linear issue (`importer/daily.py`, ABC-607).
* Spend: a cap on the bank API calls per import (`IMPORT_MAX_CALLS`, ABC-573) and its own cap for the daily check (`daily.MAX_CALLS`).

## Runs on
The [application server](hosting.md) (`/srv/tally`, the normal place) or [the developer's computer](dev-setup.md) (the importer's own folder, run from the main checkout). Only one at a time: check both `status` commands, never assume which.

## Used by
* Every upload ([upload page](upload-page.md)) and the [backup](backup.md).
* The [admin page](admin-page.md) reads its state and starts and stops it.

## Touches
* [The bank API](bank-api.md) (statements, rate limits),
* [import worker](import-worker.md) and [parser](parser.md),
* [Linear](linear.md) (the daily check's red issue),
* [admin page](admin-page.md) (`queue.json`, call counts, History tab).

## Gotchas
* The importer runs the code of the release it is on; the worker script comes from the uploaded bundle (ABC-607).
  * A change to the loop counts once the importer has updated to a release holding it ([hosting](hosting.md)).
  * A change to the worker script counts at its own import.
* A fix to the importer's own upload or worker-setup path can't be imported through that importer (ABC-380). Import it by hand with `import_cli` from the plan's worktree, with the server's importer stopped after the upload and before the import (`importer stop --wait`) and started again after (`importer start`).
* The result note is read back for the admin page's History tab (`queue.result_outcome`, ABC-375): change the headline or cause line and that reader together.
* State the developer's computer needs from the server goes to the shared log store or is read over SSH, never a file on the server alone.
* The worker fetches through `origin`'s fetch URL, so disabling writes on a checkout does not stop imports.

## Avoid
* Webhooks, hosted CI, or relying on the bank beyond its plain API.
* "Start the importer" as a to-do or release step.

## Removed
None known.

## Quality
* **What matters most:** correct before fast; no statement is written twice.
* **Invariants:**
  * Only the importer writes the ledger.
  * The import queue retries failed imports only on user request (ABC-764).
  * The daily consistency check may read but never write ledger rows (ABC-607).
* **Evidence a change needs:** show the retry and ledger protections still hold on a failed
  import and a red consistency check.
