"""Simple CLI calculator."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main() -> None:
    print("Calculator")
    a = float(input("Enter first number: "))
    op = input("Enter operation (+, -, *, /): ").strip()
    b = float(input("Enter second number: "))

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if op not in operations:
        raise ValueError("Unsupported operation")

    result = operations[op](a, b)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
