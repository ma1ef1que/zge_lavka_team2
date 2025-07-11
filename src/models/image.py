from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base import Base

if TYPE_CHECKING:
    from .message import Message


class Image(Base):
    """Модель для хранения информации об изображениях в системе."""

    filename: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        comment='Уникальное имя файла изображения в системе хранения',
    )
    message_id: Mapped[int] = mapped_column(
        ForeignKey('message.id', ondelete='CASCADE'),
        nullable=False,
        comment='ID сообщения, к которому прикреплено изображение',
    )
    message: Mapped['Message'] = relationship(
        back_populates='images',
        lazy='selectin',
    )

    def __str__(self) -> str:
        return self.filename
