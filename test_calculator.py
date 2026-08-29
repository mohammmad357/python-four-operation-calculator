"""Tests for the four-operation calculator."""

import unittest

from calculator import calculate, format_number, parse_number


class CalculatorTests(unittest.TestCase):
    def test_addition(self) -> None:
        self.assertEqual(calculate(8, "+", 4), 12)

    def test_subtraction(self) -> None:
        self.assertEqual(calculate(8, "-", 4), 4)

    def test_multiplication(self) -> None:
        self.assertEqual(calculate(8, "*", 4), 32)

    def test_division(self) -> None:
        self.assertEqual(calculate(8, "/", 4), 2)

    def test_decimal_numbers(self) -> None:
        self.assertAlmostEqual(calculate(1.2, "+", 2.3), 3.5)

    def test_negative_numbers(self) -> None:
        self.assertEqual(calculate(-3, "*", 4), -12)

    def test_division_by_zero(self) -> None:
        with self.assertRaisesRegex(ZeroDivisionError, "تقسیم بر صفر"):
            calculate(10, "/", 0)

    def test_unknown_operation(self) -> None:
        with self.assertRaisesRegex(ValueError, "عملگر"):
            calculate(10, "%", 3)

    def test_non_finite_number(self) -> None:
        with self.assertRaisesRegex(ValueError, "متناهی"):
            calculate(float("inf"), "+", 3)

    def test_parse_valid_number(self) -> None:
        self.assertEqual(parse_number(" -12.5 "), -12.5)

    def test_parse_invalid_number(self) -> None:
        with self.assertRaisesRegex(ValueError, "عدد معتبر"):
            parse_number("hello")

    def test_parse_non_finite_number(self) -> None:
        with self.assertRaisesRegex(ValueError, "متناهی"):
            parse_number("nan")

    def test_format_whole_number(self) -> None:
        self.assertEqual(format_number(12.0), "12")

    def test_format_decimal_number(self) -> None:
        self.assertEqual(format_number(12.5), "12.5")

    def test_format_avoids_floating_point_noise(self) -> None:
        self.assertEqual(format_number(0.1 + 0.2), "0.3")

    def test_format_negative_zero(self) -> None:
        self.assertEqual(format_number(-0.0), "0")


if __name__ == "__main__":
    unittest.main()
