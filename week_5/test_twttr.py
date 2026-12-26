from twttr import shorten

def test_words():
    assert shorten("word") == 'wrd'
    assert  shorten('apple') == 'ppl'

def test_alphanumeric():
    assert  shorten('abc12') == 'bc12'
    assert  shorten('12acb') == '12cb'
    assert  shorten('bc12') == 'bc12'

