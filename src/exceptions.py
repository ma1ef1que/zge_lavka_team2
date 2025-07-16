from fastapi import HTTPException


class BaseExceptions(Exception):
    """Базовый класс кастомных исключений."""

    detail = 'Error'

    def __init__(self) -> None:
        """__init__."""
        super().__init__(self.detail)


class ObjectNotFoundException(BaseExceptions):
    """Ошибка отсутствия объекта в БД."""

    detail = 'Объект не найден.'


class MessageHTTPExceptions(HTTPException):
    """Базовый класс HTTPExceptions."""

    status_code = 500
    detail = None

    def __init__(self) -> None:
        """__init__."""
        super().__init__(status_code=self.status_code, detail=self.detail)


class MessageNotFoundHTTPException(MessageHTTPExceptions):
    """Ошибка отсутствия объекта сообщения в БД."""

    status_code = 404
    detail = 'Сообщение не найдено'


class UserNotFoundHTTPException(MessageHTTPExceptions):
    """Ошибка отсутствия объекта пользователя в БД."""

    status_code = 404
    detail = 'Пользователь не найден'
