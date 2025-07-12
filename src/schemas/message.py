from typing import List

from pydantic import BaseModel

from src.schemas.image import ImageRead


class MessageBase(BaseModel):
    """Базовая схема сообщения."""

    id: int
    title: str
    text: str

    class Config:
        """Конфигурация Pydantic: включить ORM режим."""

        orm_mode = True


class MessageReadChildren(MessageBase):
    """Схема дочернего сообщения."""

    pass


class MessageRead(MessageBase):
    """Схема сообщения с изображениями и дочерними сообщениями."""

    images: list[ImageRead] = []
    parent_id: int | None = None
    children: List[MessageReadChildren] = []
