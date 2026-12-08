import pytest

from algolab.errors import InvalidInputError
from algolab.recursion import gcd_finder_iterate, gcd_finder_recursive


@pytest.mark.parametrize("find", [gcd_finder_iterate, gcd_finder_recursive])
def test_gcd(find, read_example) -> None:
    """НОД находится для всех примеров."""
    for case in read_example("gcd.json"):
        assert find(case["a"], case["b"]) == case["expected"]


@pytest.mark.parametrize("find", [gcd_finder_iterate, gcd_finder_recursive])
def test_bad_number(find, settings) -> None:
    """Строки, дроби и bool не подходят."""
    for value in settings["bad_numbers"]:
        with pytest.raises(InvalidInputError):
            find(value, settings["size"])
        with pytest.raises(InvalidInputError):
            find(settings["size"], value)
