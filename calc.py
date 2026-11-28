"""Simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return float("nan")
    return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}

history = []


def main():
    print("Calculator with History")
    a = float(input("First number: "))
    op = input("Operator (+ - * /): ").strip()
    b = float(input("Second number: "))
    result = OPERATIONS[op](a, b)
    history.append(f"{a} {op} {b} = {result}")
    print("Result:", result)
    print("History:", history)


if __name__ == "__main__":
    main()
