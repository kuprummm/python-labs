from .errors import InvalidInputError


def gcd_finder_iterate(a: int, b: int) -> int:
    """Найти НОД двух чисел через цикл."""

    if type(a) is not int or type(b) is not int:
        raise InvalidInputError("Значения должными быть целыми")

    a = abs(a)
    b = abs(b)

    while b != 0:
        temp = a % b
        a = b
        b = temp

    return a


def gcd_finder_recursive(a: int, b: int) -> int:
    """Найти НОД двух чисел через рекурсию."""

    if type(a) is not int or type(b) is not int:
        raise InvalidInputError("Значения должными быть целыми")

    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd_finder_recursive(b, a % b)


if __name__ == "__main__":
    print(gcd_finder_recursive(18, 12))
    print(gcd_finder_recursive(12, 18))
    print(gcd_finder_iterate(18, 12))
    print(gcd_finder_iterate(18, 12))
