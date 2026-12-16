MINOR
The pages skill now runs the suite's Go tool, `.fomo-bin/fomo pages`, with no Python; the Python script is gone.
A `credential_helper` in `efiongs-fomo-pages.toml` that names the old Python placeholder (a word in braces, `python`) must change before you install: the tool no longer fills it, so publishing exits 3 and nothing is published. `{checkout}` still works.
The tool is built for Windows x86-64, Linux x86-64 and macOS arm64. On Intel Macs, Linux arm64 and Windows arm64 the launcher exits 2 and the session attaches the file instead.
