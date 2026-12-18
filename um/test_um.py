from um import count


def test_single_and_punctuation():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1


def test_multiple_and_case():
    assert count("Um, thanks, um...") == 2
    assert count("UM um uM") == 3


def test_substrings_ignored():
    assert count("yummy") == 0
    assert count("instrumentation") == 0
