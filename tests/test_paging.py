from trialpad.paging import pages


def test_exact_multiple():
    assert pages(20, 10) == 2


def test_empty():
    assert pages(0, 10) == 0
