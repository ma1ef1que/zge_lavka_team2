from fastapi import Request

from src.admin.view.base import BaseAdminView
from src.models.image import Image


class ImageAdmin(BaseAdminView, model=Image):
    """Админ-класс для модели Image."""

    name = 'Картинка'
    name_plural = 'Картинки'
    column_list = [Image.id, Image.message_id, Image.filename]

    def is_visible(self, request: Request) -> bool:
        """Определяет, виден ли раздел в меню."""
        return False

    def is_accessible(self, request: Request) -> bool:
        """Определяет, доступен ли раздел."""
        return True

    can_create = False
    can_edit = False
    can_delete = False
