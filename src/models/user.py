from enum import Enum

from sqlalchemy import BigInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from src.core.base import AuditMixin, Base


class UserRole(str, Enum):
    """Системные роли пользователей."""

    USER = 'user'
    MANAGER = 'manager'
    ADMIN = 'admin'

    def __str__(self) -> str:
        return self.value


class User(Base, AuditMixin):
    """Модель пользователя системы."""

    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        index=True,
        nullable=True,
        comment='Уникальный идентификатор пользователя в Telegram',
    )

    username: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
        comment='Имя пользователя в Telegram',
    )

    role: Mapped[UserRole] = mapped_column(
        String(20),
        default=UserRole.USER.value,
        nullable=False,
        comment='Системная роль пользователя',
    )

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment='Пароль пользователя',
    )
