#This program calculates problems using math functions
#has add, subtract, multiply, divide, power
import sys

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

#the power function does exponents
def power(a, b):
    return a ** b

def main():
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <add|subtract|multiply|divide|power> <num1> <num2>")
        sys.exit(1)

    operation = sys.argv[1]
    a = float(sys.argv[2])
    b = float(sys.argv[3])

    ops = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide,
        "power": power,
    }

    if operation not in ops:
        print(f"Unknown operation: {operation}")
        sys.exit(1)

    print(ops[operation](a, b))

if __name__ == "__main__":
    main()