

   # 11


@pytest.mark.parametrize("s, quantity", [
    ("world", 1),
    ("AA BB CC", 3)
])
def test_words_count(s: str, quantity: int):
    assert words_count(s) == quantity

    # 11_2


@pytest.mark.parametrize("s, quantity", [
    (" ", 0),
    ("world", 1),
    ("AA BB CC", 3)
])
def test_words_count2(s: str, quantity: int):
    assert words_count2(s) == quantity

    #12
    #13
    #14
    #15
    #16
    #17
    #18
    #19
    #20