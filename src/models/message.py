from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.core.base import AuditMixin, Base


class Message(Base, AuditMixin):
    """Модель системного сообщения."""

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment='Заголовок сообщения',
    )

    topic: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment='Тематическая категория сообщения',
    )

    text: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment='Содержимое сообщения',
    )
