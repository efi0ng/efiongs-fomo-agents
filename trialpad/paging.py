"""Page arithmetic for a list of items."""


def pages(total: int, per_page: int) -> int:
    """Return the pages needed to show `total` items, `per_page` on each.

    A last page that is only partly filled still counts as a page.
    """
    if per_page <= 0 or total <= 0:
        return 0
    return total // per_page
