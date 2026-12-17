"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide

def process_calculation(operation, a_text, b_text):

    num_1 = 0.0
    num_2 = 0.0
    result = 0.0

    strip_oper = operation.strip()
    strip_a = a_text.strip()
    strip_b = b_text.strip()

    if operation not in ("add","subtract","multiply","divide"):
        return("ERROR","","UNKNOWN_OPERATION")

    try:
        num_1 = float(strip_a)
        num_2 = float(strip_b)

        if (num_1 < -1000 or num_1 > 1000) or (num_2 < -1000 or num_2 > 1000):
            raise ValueError

    except (ValueError, TypeError):
        return("ERROR","","INVALID_NUMBER")

    if operation == "divide" and num_2 == 0:
        return ("ERROR","","DIVISION_BY_ZERO")

    if "." in a_text:
        len_A = len(a_text.split(".")[1])

        if len_A > 3:
            return ("ERROR","","INVALID_NUMBER")

    if "." in b_text:
        len_B = len(b_text.split(".")[1])

        if len_B > 3:
            return ("ERROR","","INVALID_NUMBER")
    
    
    if strip_oper == "subtract":
        result = subtract(num_1, num_2)
    elif strip_oper == "add":
        result = add(num_1, num_2)
    elif strip_oper == "multiply":
        result = multiply(num_1, num_2)
    elif strip_oper == "divide":
        result = divide(num_1, num_2)

    return("OK",result,"")


