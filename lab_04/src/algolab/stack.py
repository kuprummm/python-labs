from .errors import EmptyStackError


class Stack:
    """Стек элементов."""

    def __init__(self) -> None:
        """Описание класса."""
        self._items: list[object] = []

    def pop(self) -> object:
        """Достать и удалить последний элемент стека."""

        if not self._items:
            raise EmptyStackError("Из пустого стека нельзя удалить элемент.")

        return self._items.pop()

    def peek(self) -> object:
        """Достать и удалить последний элемент стека."""

        if not self._items:
            raise EmptyStackError("Из пустого стека нельзя удалить элемент.")

        return self._items[-1]

    def push(self, item: object) -> None:
        """Добавить элемент в стек."""

        self._items.append(item)

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)
