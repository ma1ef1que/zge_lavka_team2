from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from .base import BaseCreateUpdateSchema


class MessageBase(BaseCreateUpdateSchema):
    """Базовая схема сообщения."""

    title: str = Field(..., max_length=255, description='Заголовок сообщения')
    topic: str = Field(..., max_length=100, description='Тема сообщения')
    text: str = Field(..., description='Текст сообщения')


class MessageCreate(MessageBase):
    """Схема для создания сообщения."""

    pass


class MessageUpdate(BaseCreateUpdateSchema):
    """Схема для обновления сообщения."""

    title: Optional[str] = Field(
        None, max_length=255, description='Заголовок сообщения')
    topic: Optional[str] = Field(
        None, max_length=100, description='Тема сообщения')
    text: Optional[str] = Field(None, description='Текст сообщения')
    is_active: Optional[bool] = Field(None, description='Активно ли сообщение')


class MessageResponse(BaseModel):
    """Схема для аннотации возврата сообщения из БД."""

    id: int
    title: str
    topic: str
    text: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
