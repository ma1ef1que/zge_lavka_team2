from enum import Enum

from pydantic import BaseModel


class UserRole(str, Enum):
    """Роли пользователей."""

    USER = 'user'
    MANAGER = 'manager'
    ADMIN = 'admin'


class UserRead(BaseModel):
    """Схема ответа с данными пользователя."""

    id: int
    telegram_id: int
    username: str
    role: UserRole

    class Config:
        """Конфигурация Pydantic-схемы: включить режим ORM."""

        from_attributes = True
