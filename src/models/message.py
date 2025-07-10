from typing import TYPE_CHECKING, Optional

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base import AuditMixin, Base

if TYPE_CHECKING:
    from .image import Image


class Message(Base, AuditMixin):
    """Модель системного сообщения."""

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment='Заголовок сообщения',
    )
    parent_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey('message.id', name='fk_message_parent'),
        nullable=True,
    )
    parent: Mapped[Optional['Message']] = relationship(
        remote_side='Message.id',
        back_populates='replies',
    )
    replies: Mapped[list['Message']] = relationship(
        back_populates='parent',
    )
    text: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment='Содержимое сообщения',
    )
    images: Mapped[list['Image']] = relationship(
        back_populates='message',
        cascade='all, delete-orphan',
    )

    def __str__(self) -> str:
        return self.title
