# System map

One card per mechanism this repository owns beyond the skills' own text, each listing the files it describes (`paths`). `map-check` checks the format and, at a pull request, that a change under a card's paths comes with its card. The skills and agents describe themselves: no card takes in all of `skills/` or `agents/`, nor `changes/`.

## Package and clients

* [package-layout](package-layout.md): the package manifest and the test that holds the layout.
* [linear-client](linear-client.md): the Linear client (the suite's Go tool, as its callers use it).
* [pages-client](pages-client.md): the caller of the suite's Go tool that publishes pages to a pages repository.
* [map-launcher](map-launcher.md): runs the pinned `map-check`, moves the pin and holds the map caretaker's settings files.

## Build and release

* [release](release.md): change files, the change check and the release workflow.
* [commit-hooks](commit-hooks.md): what keeps secrets and private terms out of this repository: its hook settings, the denylist and the workflows' scans.

## Standing rules

* [quality-profile](quality-profile.md): this repository's test level and checks; the ranking, principles and owner checks are `efiongs-fomo`'s.
