from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("Hello, Newman") == 0
    assert value("HELLO THERE") == 0


def test_h_only():
    assert value("hi") == 20
    assert value("How are you?") == 20
    assert value("Hey") == 20


def test_other():
    assert value("What's happening?") == 100
    assert value("Good morning") == 100
    assert value("123") == 100
