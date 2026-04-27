import unittest

import calculator


class CalculatorTests(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(calculator.calculate(2, "+", 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(calculator.calculate(10, "-", 4), 6)

    def test_multiply(self) -> None:
        self.assertEqual(calculator.calculate(2.5, "*", 4), 10)

    def test_divide(self) -> None:
        self.assertEqual(calculator.calculate(10, "/", 2), 5)

    def test_unsupported_operation(self) -> None:
        with self.assertRaises(ValueError):
            calculator.calculate(1, "^", 2)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ValueError):
            calculator.calculate(1, "/", 0)


if __name__ == "__main__":
    unittest.main()
