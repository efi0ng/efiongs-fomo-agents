MINOR
The PM skill's check is now the command `.fomo-bin/fomo pm-check`, with no arguments, on Windows, Mac and Linux. `skills/efiongs-fomo-pm/scripts/pm-check.ps1` is deleted.

A project whose card or allow rule names `pm-check.ps1` changes both when it installs this release: the command is `.fomo-bin/fomo pm-check` (Claude Code `PowerShell(.fomo-bin/fomo pm-check)` or `Bash(.fomo-bin/fomo pm-check)`; OpenCode a shell rule for it).

Every computer that runs a PM needs the folder `~/.config/efiongs-fomo/pm/` (`pm.toml`, `page.md`, `notes.md`). The PM asks the owner at its first check and writes `pm.toml`. Add `Read(~/.config/efiongs-fomo/pm/**)` and `Edit(~/.config/efiongs-fomo/pm/**)` to the allow rules (OpenCode: its file rules for that folder; PI needs none). A PM's existing page, at the path the project's card named, moves to `~/.config/efiongs-fomo/pm/page.md` (at most 3,000 bytes), and its how-to notes to `notes.md` (at most 2,000 bytes). A project's card keeps only its own rulings; what concerns the owner and the computer moves to `notes.md`.

The PM now also watches and messages every session labelled `pm=steer` in any space; it still interrupts and stops only its own space's sessions.
