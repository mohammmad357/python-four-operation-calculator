"""A small command-line calculator for the four basic arithmetic operations."""

from __future__ import annotations

import math
import operator
from collections.abc import Callable


OPERATIONS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def calculate(first_number: float, operation: str, second_number: float) -> float:
    """Calculate a result using one of the four supported operations.

    Raises:
        ValueError: If ``operation`` is not one of +, -, * or /.
        ZeroDivisionError: If division by zero is requested.
    """

    first_number = float(first_number)
    second_number = float(second_number)

    if not math.isfinite(first_number) or not math.isfinite(second_number):
        raise ValueError("فقط عددهای متناهی قابل محاسبه هستند.")

    if operation not in OPERATIONS:
        raise ValueError("عملگر باید یکی از +، -، * یا / باشد.")

    if operation == "/" and second_number == 0:
        raise ZeroDivisionError("تقسیم بر صفر امکان‌پذیر نیست.")

    return OPERATIONS[operation](first_number, second_number)


def parse_number(value: str) -> float:
    """Convert user input to a finite number with a friendly error message."""

    try:
        number = float(value)
    except ValueError as error:
        raise ValueError("لطفاً یک عدد معتبر وارد کنید.") from error

    if not math.isfinite(number):
        raise ValueError("فقط عددهای متناهی قابل محاسبه هستند.")

    return number


def format_number(value: float) -> str:
    """Format a result for people, avoiding unnecessary decimal noise."""

    if value == 0:
        return "0"
    return str(int(value)) if value.is_integer() else format(value, ".12g")


def main() -> None:
    """Run the interactive calculator."""

    print("ماشین حساب چهار عمل اصلی")
    print("برای خروج، در هر مرحله q را وارد کنید.\n")

    while True:
        first_input = input("عدد اول: ").strip()
        if first_input.lower() == "q":
            break

        operation = input("عملگر (+، -، *، /): ").strip()
        if operation.lower() == "q":
            break

        second_input = input("عدد دوم: ").strip()
        if second_input.lower() == "q":
            break

        try:
            first_number = parse_number(first_input)
            second_number = parse_number(second_input)
            result = calculate(first_number, operation, second_number)
        except ValueError as error:
            print(f"خطا: {error}\n")
            continue
        except ZeroDivisionError as error:
            print(f"خطا: {error}\n")
            continue

        print(f"نتیجه: {format_number(result)}\n")

    print("خدانگهدار!")


if __name__ == "__main__":
    main()

