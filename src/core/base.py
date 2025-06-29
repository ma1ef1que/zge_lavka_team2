from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    declared_attr,
    mapped_column,
)


class Base(DeclarativeBase):
    """Базовый класс для всех моделей SQLAlchemy."""

    @declared_attr.directive
    def __tablename__(self) -> str:
        """Автоматическое определение имени таблицы из имени класса."""
        return self.__name__.lower().replace('model', '').replace('table', '')


class AuditMixin:
    """Миксин для стандартных аудит-полей."""

    id: Mapped[int] = mapped_column(primary_key=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment='Дата создания записи',
        index=True,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment='Дата последнего обновления',
    )

    is_active: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
        comment='Флаг активности записи',
        index=True,
    )
