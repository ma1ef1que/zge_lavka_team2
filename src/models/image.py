from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base import Base

if TYPE_CHECKING:
    from .message import Message


class Image(Base):
    """Модель для хранения информации об изображениях в системе."""

    filename: Mapped[str] = mapped_column(unique=True)
    message_id: Mapped[int] = mapped_column(ForeignKey('message.id'))
    message: Mapped['Message'] = relationship(back_populates='images')
