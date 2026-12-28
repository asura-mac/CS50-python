from vanity import is_valid
def test_is_valid():
    assert is_valid('asd123') == True
    assert is_valid('as12a') == False
    assert is_valid(',.,.12') == False
    assert is_valid('a012d') == False