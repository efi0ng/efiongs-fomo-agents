---
name: efiongs-fomo-pages
description: "Use when you made an HTML or Markdown page the owner should open on any device: publish it to the project's pages repository and put its link on the issue."
---

# Pages client

`.fomo-bin/fomo pages` (the suite's Go tool, no Python; it needs `git`) publishes a page to `<team>/<issue or plan>/<filename>` in a private git repository (the team is the issue key's, `ABC` for `ABC-12`, from any checkout; for any other name, the settings file's `team`) and prints its full link as the last line. Run it from the project root:

```
.fomo-bin/fomo pages publish FILE --to ISSUE/NAME.html
.fomo-bin/fomo pages list [ISSUE]
.fomo-bin/fomo pages remove ISSUE/NAME.html
```

* Settings are in `efiongs-fomo-pages.toml` at the project's root (found from the current folder upward): `team` (the folder for a name that is no issue key, and for `list` with no issue), `repository`, `base`, and optionally `credential_helper` (the command may hold `{checkout}` only, the settings file's folder; a command naming `{python}` exits 3: it is no longer filled). The skill holds no address.
* Only `.html` and `.md`; a name that leaves its folder, ends in a dot, or is a Windows device name (`NUL`, `CON`, `COM1` ...), is refused (exit 1); a link in the repository is never followed (exit 3). Publishing a file unchanged succeeds with the same link. A push another agent made first is retried on the newer copy, up to 5 times; never forced.
* Exit 1 is a bad request (`error:`). Any exit but 0 and 1 means not published (3 prints `not published:`, the reason and the file's absolute path, no link; 2 is a wrong command line or no build of the tool for this machine): attach the file to the issue instead (`.fomo-bin/fomo linear attach`).
* Put a published page's link on its issue with `.fomo-bin/fomo linear link ISSUE URL --title T`; run again with the same address it stays one link; if that `link` fails, attach the file instead.
* A page's scripts run in a sandbox that blocks requests but not every navigation: publish only pages you wrote yourself, with no third-party scripts.
