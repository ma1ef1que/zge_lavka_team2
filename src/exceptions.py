class BookingsExceptions(Exception):
    """Базовый класс кастомных исключений."""

    detail = "Error"

    def __init__(self) -> None:
        """__init__."""
        super().__init__(self.detail)


class ObjectNotFoundException(BookingsExceptions):
    """Ошибка отсутствия объекта в БД."""

    detail = "Объект не найден."
