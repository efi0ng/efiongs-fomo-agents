1. Change: keep failed imports out of automatic retries when the new worker starts retrying held imports.
   - Evidence: ABC-764 decision 2 (owner); `tally/importer/queue.py`, manual retry path.
   - Invariant: import-queue: The import queue retries failed imports only on user request (ABC-764).
2. Question: should an import on hold show which blocker is still open?
   - Evidence: `tally/templates/import.jinja`, held row shows only the state.

Not checked: whether the bank sends a reason when lifting its rate limit.
