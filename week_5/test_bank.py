from bank import value
def test_greeting():
    assert value('') == 100
    assert value('.') == 100
    assert value('hell') == 20
    assert value('hello!') == 0