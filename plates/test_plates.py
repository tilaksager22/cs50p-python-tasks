from plates import is_valid


def test_length():
    assert is_valid("A") is False
    assert is_valid("ABCDEFG") is False
    assert is_valid("CS50") is True
    assert is_valid("AB") is True


def test_start_letters():
    assert is_valid("12345") is False
    assert is_valid("5A") is False
    assert is_valid("A1") is False


def test_number_placement_and_leading_zero():
    assert is_valid("CS05") is False
    assert is_valid("CS50P") is False
    assert is_valid("AAA222") is True


def test_punctuation_and_spaces():
    assert is_valid("PI3.14") is False
    assert is_valid("CS 50") is False
    assert is_valid("CS50!") is False
