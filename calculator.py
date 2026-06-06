"""간단한 사칙연산 계산기 모듈."""


def add(a: float, b: float) -> float:
    """두 수를 더한다."""
    return a + b


def subtract(a: float, b: float) -> float:
    """두 수를 뺀다."""
    return a - b


def multiply(a: float, b: float) -> float:
    """두 수를 곱한다."""
    return a * b


def divide(a: float, b: float) -> float:
    """두 수를 나눈다. 0으로 나누면 예외를 발생시킨다."""
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b


def power(a: float, b: float) -> float:
    """a의 b제곱을 계산한다."""
    return a ** b


if __name__ == "__main__":
    print("2 + 3 =", add(2, 3))
    print("10 - 4 =", subtract(10, 4))
    print("6 * 7 =", multiply(6, 7))
    print("20 / 5 =", divide(20, 5))
    print("2 ^ 3 =", power(2, 3))
