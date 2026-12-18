PATCH

`efiongs-fomo-pm`: the PM heartbeat runs about every 15 minutes, off the `:00` minute (e.g. `7-59/15 * * * *`), instead of every 5. A running PM keeps its old heartbeat until it is started again.
