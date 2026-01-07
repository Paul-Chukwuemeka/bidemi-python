from math import isnan

def multiply(a,b):
    if isnan(a) or isnan(b):
        print("Invalid value")
    else:
        print(f"answer is: \n {a * b}")


def addition(a,b):
    if isnan(a) or isnan(b):
        print("Invalid value")
    else:
        print(f"answer is: \n {a + b}")
        
def subtraction(a,b):
    if isnan(a) or isnan(b):
        print("Invalid value")
    else:
        print(f"answer is: \n {a - b}")
        
def division(a,b):
    if isnan(a) or isnan(b):
        print("Invalid value")
    else:
        print(f"answer is: \n {a / b}")