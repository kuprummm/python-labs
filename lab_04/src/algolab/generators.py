import random

from .errors import InvalidInputError


def random_numbers(size: int, seed: int | None = None) -> list[int]:
    """Создать список случайных целых чисел."""

    if type(size) is not int or size < 0:
        raise InvalidInputError(
            "Количество чисел должно быть целым неотрицательным числом."
        )

    result: list[int] = []

    generator = random.Random(seed)

    for i in range(size):
        result.append(generator.randint(-5000, 5000))

    return result


def sorted_numbers(size: int, seed: int | None = None) -> list[int]:
    """Создать список чисел по возрастанию."""

    numbers = random_numbers(size, seed)

    numbers.sort()

    return numbers


def sorted_reversed_numbers(size: int, seed: int | None = None) -> list[int]:
    """Создать список чисел по убыванию."""

    numbers = random_numbers(size, seed)

    numbers.sort(reverse=True)

    return numbers


def nearly_sorted_numbers(size: int, seed: int | None = None) -> list[int]:
    """Создать почти отсортированный список."""

    numbers = sorted_numbers(size, seed)

    if size < 2:
        return numbers

    rng = random.Random(seed)
    much_spwap = max(1, size // 50)

    for i in range(much_spwap):
        first = rng.randint(0, size - 1)
        second = rng.randint(0, size - 1)
        while second == first:
            second = rng.randint(0, size - 1)

        temp = numbers[first]
        numbers[first] = numbers[second]
        numbers[second] = temp

    return numbers


def repeated_numbers(size: int, seed: int | None = None) -> list[int]:
    """Создать список с большим количеством повторов."""

    if type(size) is not int or size < 0:
        raise InvalidInputError(
            "Количество чисел должно быть целым неотрицательным числом."
        )

    result: list[int] = []

    generator = random.Random(seed)

    for i in range(size):
        result.append(generator.randint(-4, 5))

    return result
