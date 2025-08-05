#simple calculator functions
def add(a,b):
    return a +b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

def calculate():
    a = int(input("Choose a number: "))
    b = int(input("Choose a number: "))
    operation = (input("Choose operation: "))
    if operation == "add":
        result = add(a,b)
        print (result)
    elif operation == "subtract":
        result = subtract(a,b)
        print (result)
    elif operation == "multiply":
        result = multiply(a,b)
        print (result)
    elif operation == "divide":
        result = divide(a,b)
        print (result)
    else:
        print("please choose: add, subtract, multiply, or divide")

calculate()