"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, sub, multiply, divide, main

def process_calculation(operation, a_text, b_text):

  
    """Return (status, result, error_code) for one calculation.
    
    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    strip_oper = operation.strip()
    strip_a = a_text.strip()
    strip_b = b_text.strip()
    
    if strip_oper == "-":
        print("result: ",sub(strip_a, strip_b))
    elif strip_oper == "+":
        print("result: ",add(strip_a, strip_b))
    elif strip_oper == "*":
        print("result: ",multiply(strip_a, strip_b))
    elif strip_oper == "/":
        print("result: ",divide(strip_a, strip_b))
    else:
        print("unknown operator: ",strip_oper)


    raise NotImplementedError("Complete process_calculation for the coursework")
