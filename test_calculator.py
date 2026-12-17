from calculator import CircleArea, multiply, divide, add, subtract

def test_multiply():
    assert multiply(1,3) == 3

def test_divide():
    assert divide(6,3) == 2

def test_add():
    assert add(6,5) == 11

def test_sub():
    assert subtract(6,5) == 1


def test_circleArea():
    assert CircleArea(-4) == "Error"

def test_circleAreaSuccess():
    assert CircleArea(4) == 50.24