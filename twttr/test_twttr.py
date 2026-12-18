from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"
    assert shorten("hello") == "hll"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("AEIOU") == ""


def test_mixed_case():
    assert shorten("HeLLo, WoRLd!") == "HLL, WRLd!"


def test_numbers_and_punctuation():
    assert shorten("CS50!") == "CS50!"
    assert shorten("1234") == "1234"
