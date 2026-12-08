from .errors import InvalidInputError


def quickselect(items: list[int], k: int) -> int:
    """Найти k-й элемент по возрастанию."""

    if not isinstance(items, list):
        raise InvalidInputError("List должен быть списоком.")

    if type(k) is not int:
        raise InvalidInputError("K должен быть целым положительным числом.")

    if not items:
        raise InvalidInputError("Список не должен юыть пустым.")

    if not (1 <= k <= len(items)):
        raise InvalidInputError("K должно быть в диапозоне от 1 до длинны списка.")

    numbers = items.copy()

    while True:
        main_digit = numbers[len(numbers) // 2]

        less: list[int] = []
        equal: list[int] = []
        bigger: list[int] = []

        for number in numbers:
            if number < main_digit:
                less.append(number)
            elif number == main_digit:
                equal.append(number)
            else:
                bigger.append(number)

        if k <= len(less):
            numbers = less
        elif k <= len(less) + len(equal):
            return main_digit
        else:
            k -= len(less) + len(equal)
            numbers = bigger
