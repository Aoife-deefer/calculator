
from calculator import CircleArea, multiply, divide, add, subtract
from batch_calculator import process_calculation


def test_multiply():
    assert multiply(1,3) == 3

def test_divide():
    assert divide(6,3) == 2

def test_add():
    assert add(6,5) == 11

def test_subtract():
    assert subtract(6,5) == 1

def test_negative():
    assert multiply(-2,-3) == 6

def test_decimal():
    assert subtract(3.5,1.25) == 2.25

def test_whitspace():
    assert divide( 6,3  ) == 2

def test_unknown_operation():
    assert process_calculation("square","5","3") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
    assert process_calculation("add","1","b")== ("ERROR", "", "INVALID_NUMBER")

def test_zero_division():
    assert process_calculation("divide","3","0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_unknown_error_priority():
    assert process_calculation("square","1","a")== ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_error_priority():
    assert process_calculation("divide","a","0") == ("ERROR", "", "INVALID_NUMBER")

def test_three_decimal():
    assert process_calculation("add","5.2345","4")== ("ERROR", "", "INVALID_NUMBER")



def test_circleArea():
    assert CircleArea(-4) == "Error"

def test_circleAreaSuccess():
    assert CircleArea(4) == 50.24