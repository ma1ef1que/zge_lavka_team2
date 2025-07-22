from typing import Any

from fastapi import Request
from sqladmin import ModelView
from sqlalchemy import case, desc, select
from sqlalchemy.sql import Select

PAGE_SIZE = 10
PAGE_SIZE_OPTIONS = [10, 25, 50, 100]


class BaseAdminView(ModelView):
    """Базовый класс для всех моделей SQLAdmin."""

    page_size = PAGE_SIZE
    page_size_options = PAGE_SIZE_OPTIONS

    def list_query(self, request: Request) -> Any:
        """Универсальный запрос для списка объектов любой модели."""
        query: Select = select(self.model)
        if hasattr(self.model, 'is_active') and hasattr(
            self.model,
            'created_at',
        ):
            query = query.order_by(
                case((self.model.is_active, 0), else_=1),
                desc(self.model.created_at),
            )
        elif hasattr(self.model, 'created_at'):
            return query.order_by(desc(self.model.created_at))
        return query
