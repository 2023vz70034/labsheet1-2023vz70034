import calculator

def test_add():
    assert calculator.add(1, 2) == 3

def test_subtract():
    assert calculator.subtract(6, 3) == 3

def test_multiply():
    assert calculator.multiply(3, 3) == 9

def test_divide():
    assert calculator.divide(10, 5) == 2
