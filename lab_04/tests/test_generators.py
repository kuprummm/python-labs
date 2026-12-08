import random

import pytest

from algolab.errors import InvalidInputError
from algolab.generators import (
    nearly_sorted_numbers,
    random_numbers,
    repeated_numbers,
    sorted_numbers,
    sorted_reversed_numbers,
)

GENERATORS = [
    random_numbers,
    sorted_numbers,
    sorted_reversed_numbers,
    nearly_sorted_numbers,
    repeated_numbers,
]


@pytest.mark.parametrize("generator", GENERATORS)
def test_size(generator, settings) -> None:
    """Получаем нужное количество целых чисел."""
    for size in settings["sizes"]:
        result = generator(size, settings["seeds"][0])
        assert isinstance(result, list)
        assert len(result) == size
        assert all(type(number) is int for number in result)


@pytest.mark.parametrize("generator", GENERATORS)
def test_seed(generator, settings) -> None:
    """С одинаковым сидом получаем одинаковый список."""
    seed = settings["seeds"][0]
    assert generator(settings["size"], seed) == generator(settings["size"], seed)


@pytest.mark.parametrize("generator", GENERATORS)
def test_other_seed(generator, settings) -> None:
    """На большом списке разные сиды дают разные данные."""
    first, second = settings["seeds"]
    assert generator(settings["size"], first) != generator(settings["size"], second)


@pytest.mark.parametrize("generator", GENERATORS)
def test_bad_size(generator, settings) -> None:
    """Отрицательный размер и неправильные типы не подходят."""
    for size in settings["bad_sizes"]:
        with pytest.raises(InvalidInputError):
            generator(size, settings["seeds"][0])


@pytest.mark.parametrize("generator", GENERATORS)
def test_global_random(generator, settings) -> None:
    """Генератор не меняет общий random."""
    old = random.getstate()
    generator(settings["size"], settings["seeds"][0])
    assert random.getstate() == old


def test_order(settings) -> None:
    """Прямой и обратный списки содержат те же случайные числа."""
    size = settings["size"]
    seed = settings["seeds"][0]
    numbers = random_numbers(size, seed)
    assert sorted_numbers(size, seed) == sorted(numbers)
    assert sorted_reversed_numbers(size, seed) == sorted(numbers, reverse=True)


def test_nearly_sorted(settings) -> None:
    """Почти отсортированный список сохраняет числа и меняет мало позиций."""
    size = settings["size"]
    seed = settings["seeds"][0]
    before = sorted_numbers(size, seed)
    after = nearly_sorted_numbers(size, seed)
    assert sorted(after) == before
    changes = sum(first != second for first, second in zip(before, after))
    assert changes <= size // 10


def test_repeated(settings) -> None:
    """В большом списке много одинаковых чисел."""
    result = repeated_numbers(settings["size"], settings["seeds"][0])
    assert len(set(result)) <= len(result) // 5
    assert len(set(result)) < len(result)
