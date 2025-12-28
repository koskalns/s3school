from basics import sum_all

def test_sum_all_simple():
    assert sum_all([1, 2, 3]) == 6

def test_sum_all_negative():
    assert sum_all([-1, 1]) == 1