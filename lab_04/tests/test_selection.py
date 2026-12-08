import pytest

from algolab.errors import InvalidInputError
from algolab.quickselect import quickselect


@pytest.mark.parametrize(
    "name", ["numbers.json", "one.json", "duplicates.json", "negative.json"]
)
def test_find(read_example, name: str) -> None:
    """Каждый номер даёт правильное число, исходный список не меняется."""
    items = read_example(name)
    old = items.copy()
    expected = sorted(items)
    for k in range(1, len(items) + 1):
        assert quickselect(items, k) == expected[k - 1]
        assert items == old


def test_empty(read_example) -> None:
    """В пустом списке искать нечего."""
    with pytest.raises(InvalidInputError):
        quickselect(read_example("empty.json"), 1)


def test_bad_k(numbers, settings) -> None:
    """Неправильный номер вызывает ошибку."""
    for k in settings["bad_positions"]:
        with pytest.raises(InvalidInputError):
            quickselect(numbers, k)


def test_bad_list(settings) -> None:
    """Вместо списка нельзя передать другой объект."""
    for items in settings["bad_lists"]:
        with pytest.raises(InvalidInputError):
            quickselect(items, 1)
