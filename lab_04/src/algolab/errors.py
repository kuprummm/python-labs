class AlgotirmError(Exception):
    """Ошибка программы."""


class InvalidInputError(ValueError):
    """Неправильные данные."""


class EmptyStackError(AlgotirmError):
    """Получение значений из пустого стека."""
