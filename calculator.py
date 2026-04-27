"""Simple CLI calculator with validation and reusable evaluation helpers."""

from typing import Callable


Operation = Callable[[float, float], float]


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


OPERATIONS: dict[str, Operation] = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a: float, op: str, b: float) -> float:
    """Calculate the result for the given binary operation."""
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operation: {op}")
    return OPERATIONS[op](a, b)


def _read_number(prompt: str) -> float:
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid number: {raw}") from exc


def main() -> None:
    print("Calculator")
    print("Supported operations: +, -, *, /")

    try:
        a = _read_number("Enter first number: ")
        op = input("Enter operation (+, -, *, /): ").strip()
        b = _read_number("Enter second number: ")
        result = calculate(a, op, b)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
