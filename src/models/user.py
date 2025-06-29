from enum import Enum

from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from src.core.base import Base, AuditMixin


class UserRole(str, Enum):
    USER = "user"
    MANAGER = "manager"
    ADMIN = "admin"

    def __str__(self) -> str:
        return self.value


class UserModel(Base, AuditMixin):
    """Упрощенная модель пользователя"""

    telegram_id: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        index=True,
        nullable=False,
        comment="ID пользователя в Telegram"
    )
    username: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Username пользователя в Telegram"
    )
    role: Mapped[str] = mapped_column(
        String(20),
        default=UserRole.USER.value,
        nullable=False,
        comment="Роль пользователя"
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Активен ли пользователь"
    )
