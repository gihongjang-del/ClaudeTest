"""calculator 모듈 테스트."""

import calculator


def test_add():
    assert calculator.add(2, 3) == 5


def test_subtract():
    assert calculator.subtract(10, 4) == 6


def test_multiply():
    assert calculator.multiply(6, 7) == 42


def test_divide():
    assert calculator.divide(20, 5) == 4


def test_divide_by_zero():
    try:
        calculator.divide(1, 0)
        assert False, "예외가 발생해야 합니다."
    except ValueError:
        pass


def test_power():
    assert calculator.power(2, 3) == 8
    assert calculator.power(5, 2) == 25
    assert calculator.power(10, 0) == 1


if __name__ == "__main__":
    test_add()
    test_subtract()
    test_multiply()
    test_divide()
    test_divide_by_zero()
    test_power()
    print("모든 테스트 통과!")
