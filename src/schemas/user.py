from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, SecretStr

from .base import BaseCreateUpdateSchema


class UserRole(str, Enum):
    """Роли пользователей."""

    USER = 'user'
    MANAGER = 'manager'
    ADMIN = 'admin'


class UserBase(BaseCreateUpdateSchema):
    """Базовая схема пользователя."""

    telegram_id: int = Field(..., description='ID в Telegram')
    username: str = Field(..., max_length=100,
                          description='Username в Telegram')
    role: UserRole = Field(default=UserRole.USER,
                           description='Роль пользователя')


class UserCreate(UserBase):
    """Схема создания пользователя."""

    password: SecretStr = Field(..., min_length=8,
                                description='Пароль пользователя')


class UserUpdate(BaseCreateUpdateSchema):
    """Схема для обновления пользователя."""

    username: Optional[str] = Field(
        None, max_length=100, description='Username в Telegram')
    role: Optional[UserRole] = Field(None, description='Роль пользователя')
    is_active: Optional[bool] = Field(
        None, description='Активен ли пользователь')


class UserResponse(UserBase):
    """Схема для ответа с данными пользователя."""

    id: int
    telegram_id: int
    username: str
    role: UserRole
    is_active: bool
    created_at: datetime
    updated_at: datetime


class UserUpdateTelegramId(BaseModel):
    """Схема для изменения/добваления Telegram ID."""

    telegram_id: int
