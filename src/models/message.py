from sqlalchemy import String, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from src.core.base import Base, AuditMixin


class MessageModel(Base, AuditMixin):
    """Упрощенная модель сообщения"""

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Заголовок сообщения"
    )
    topic: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Тема сообщения"
    )
    text: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Текст сообщения"
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Активно ли сообщение"
    )
