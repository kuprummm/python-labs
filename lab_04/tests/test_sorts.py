import pytest

from algolab.generators import random_numbers
from algolab.sorts import insertion_sort, merge_sort


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
@pytest.mark.parametrize(
    "name",
    [
        "numbers.json",
        "empty.json",
        "one.json",
        "sorted.json",
        "reversed.json",
        "duplicates.json",
        "negative.json",
        "strings.json",
    ],
)
def test_sort(sort, read_example, name: str) -> None:
    """Список сортируется, а исходный остаётся прежним."""
    items = read_example(name)
    old = items.copy()

    result = sort(items)

    assert result == sorted(items)
    assert items == old
    assert result is not items


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_random(sort, settings) -> None:
    """На случайных списках ответ совпадает с sorted."""
    for seed in settings["seeds"]:
        items = random_numbers(settings["size"], seed)
        old = items.copy()
        assert sort(items) == sorted(items)
        assert items == old


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_key(sort, read_example) -> None:
    """Можно сортировать пары по буквам."""
    items = read_example("pairs.json")
    old = [item.copy() for item in items]
    assert sort(items, key=lambda item: item[1]) == sorted(
        items, key=lambda item: item[1]
    )
    assert items == old


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_same_key(sort, read_example) -> None:
    """Пары с одинаковым числом не меняют свой порядок."""
    case = read_example("stable.json")
    assert sort(case["items"], key=lambda item: item[0]) == case["expected"]


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_all_same_key(sort, read_example) -> None:
    """Если все ключи одинаковые, порядок остаётся прежним."""
    items = read_example("stable.json")["items"]
    assert sort(items, key=lambda item: 0) == items


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_bad_items(sort, settings) -> None:
    """Числа и строки вместе сравнить нельзя."""
    with pytest.raises(TypeError):
        sort(settings["mixed_items"])
