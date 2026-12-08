import pytest

from algolab.errors import EmptyStackError
from algolab.stack import Stack


def test_empty() -> None:
    """Новый стек пустой."""
    stack = Stack()
    assert len(stack) == 0
    assert bool(stack) is False


def test_push(numbers) -> None:
    """После добавления растёт размер стека."""
    stack = Stack()
    for i, number in enumerate(numbers, 1):
        stack.push(number)
        assert len(stack) == i
        assert stack.peek() == number


def test_pop(numbers) -> None:
    """Последний добавленный элемент извлекается первым."""
    stack = Stack()
    for number in numbers:
        stack.push(number)
    for i, number in enumerate(reversed(numbers)):
        assert stack.pop() == number
        assert len(stack) == len(numbers) - i - 1
    assert len(stack) == 0


def test_peek(numbers) -> None:
    """Просмотр не удаляет элемент."""
    stack = Stack()
    stack.push(numbers[0])
    assert stack.peek() == numbers[0]
    assert stack.peek() == numbers[0]
    assert len(stack) == 1


def test_bool(numbers) -> None:
    """Непустой стек даёт True, а после удаления — False."""
    stack = Stack()
    stack.push(numbers[0])
    assert bool(stack) is True
    stack.pop()
    assert bool(stack) is False


@pytest.mark.parametrize("method", ["pop", "peek"])
def test_empty_error(method: str) -> None:
    """Из пустого стека нельзя получить элемент."""
    stack = Stack()
    with pytest.raises(EmptyStackError):
        getattr(stack, method)()
