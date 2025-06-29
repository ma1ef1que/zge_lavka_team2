from enum import Enum

from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from src.core.base import AuditMixin, Base


class RoleType(str, Enum):
    """Роли пользователей."""

    USER = 'user'
    MANAGER = 'manager'
    ADMIN = 'admin'

    def __str__(self) -> str:
        return self.value


class User(Base, AuditMixin):
    """Модель пользователя."""

    role: Mapped[RoleType] = mapped_column(
        SQLEnum(RoleType),
        default=RoleType.USER,
        nullable=False,
        comment='Роль пользователя в системе',
    )
