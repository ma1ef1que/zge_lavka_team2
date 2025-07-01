class BookingsExceptions(Exception):
<<<<<<< HEAD
    """Базовый класс кастомных исключений."""

    detail = "Error"

    def __init__(self) -> None:
        """__init__."""
        super().__init__(self.detail)


class ObjectNotFoundException(BookingsExceptions):
    """Ошибка отсутствия объекта в БД."""

    detail = "Объект не найден."
=======
    detail = "Error"

    def __init__(self, **kwargs):
        super().__init__(self.detail, **kwargs)


class ObjectNotFoundException(BookingsExceptions):
    detail = "Объект не найден"
>>>>>>> f9a5bab (Добавление CRUD операций, файл exceptions)
