from discount import calculate_discount
def test_TC1():
    assert calculate_discount(60000000, 20000000) == 0.1
def test_TC3():
    assert calculate_discount(30000000, 20000000) == 0
def test_TC3():
    assert calculate_discount(49000000, 2000000) == 0.1