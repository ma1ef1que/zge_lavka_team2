from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from .base import BaseCreateUpdateSchema


class MessageBase(BaseCreateUpdateSchema):
    """Базовая схема сообщения."""

    title: str = Field(..., max_length=255, description='Заголовок сообщения')
    parent: int = Field(...)
    text: str = Field(..., description='Текст сообщения')


class MessageCreate(MessageBase):
    """Схема для создания сообщения."""

    pass


class MessageUpdate(BaseCreateUpdateSchema):
    """Схема для обновления сообщения."""

    title: Optional[str] = None
    parent:  Optional[int] = None
    text: Optional[str] = None
    is_active: Optional[bool] = True


class MessageResponse(BaseModel):
    """Схема для аннотации возврата сообщения из БД."""

    id: int
    title: str
    parent: Optional["MessageResponse"] = None
    text: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
