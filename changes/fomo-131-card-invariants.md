MINOR

One admission rule for local card invariants, asked only by the map steward: executors and refinement no longer propose invariants.
The PR report shows a `Risk:` line under each quoted invariant kept at MEDIUM or HIGH.
The broad map audit leaves every invariant list as it is.
New `references/invariant-audit-prompt.md` in `efiongs-fomo-map`: a decide-only audit of one card's invariant list, which a project turns on itself; a tool to apply its decisions is to follow, so none ships with this release.
The broad map audit's procedure was rewritten in this release: it works from a scratch checklist per card, runs the project's acceptance command on its report, adds `corrected` report lines, searches the whole clone before marking a claim `[off-repo]`, and undoes cuts that cite each other's removed rule.
Executors no longer report `Proposed invariants:`: a project whose own cards name that report item should update them.
