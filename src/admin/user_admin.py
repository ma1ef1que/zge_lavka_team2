import os
import uuid
from typing import Any

import aiofiles
from fastapi import Request
from passlib.hash import bcrypt
from sqladmin import ModelView

from src.admin.forms import MessageForm, UserForm
from src.admin.validators import validate_admin_change, validate_admin_delete
from src.models.image import Image
from src.models.message import Message
from src.models.user import User


class UserAdmin(ModelView, model=User):
    """Админ-класс для модели User."""

    column_list = [User.id, User.username, User.role, User.telegram_id]
    form_columns = [
        User.username,
        User.password,
        User.role,
        User.telegram_id,
    ]
    column_sortable_list = [User.id, User.role, User.telegram_id]
    form = UserForm
    column_filters = [User.id]

    async def on_model_change(
        self,
        data: dict,
        model: User,
        is_created: bool,
        request: Request,
    ) -> None:
        """Хеширует пароль при создании или изменении пользователя."""
        if is_created:
            validate_admin_change(request)
        else:
            validate_admin_change(request)
        if 'password' in data and data['password']:
            data['password'] = bcrypt.hash(data['password'])

    async def on_model_delete(
        self,
        model: User,
        request: Request,
    ) -> None:
        """Удаляет пользователя.

        Доступно только для админа (проверка через валидатор).
        """
        validate_admin_delete(request)

    def is_accessible(self, request: Request) -> bool:
        """Определяет доступность раздела для пользователя.

        Доступ предоставляется админам и менеджерам.
        """
        return request.session.get('role') in ('admin', 'manager')

    def is_visible(self, request: Request) -> bool:
        """Определяет, виден ли раздел для пользователя (админ и менеджер)."""
        return request.session.get('role') in ('admin', 'manager')


class MessageAdmin(ModelView, model=Message):
    """Админ-класс для модели Message."""

    column_list = [
        Message.id,
        Message.title,
        Message.parent_id,
        Message.text,
        'images_preview',
        Message.is_active,
    ]
    column_details_list = [
        Message.id,
        Message.title,
        Message.parent_id,
        Message.text,
        Message.images,
        'images_preview',
        Message.is_active,
    ]
    form_columns = [
        Message.title,
        Message.parent_id,
        Message.text,
        Message.images,
        Message.is_active,
    ]
    column_sortable_list = [
        Message.id,
        Message.title,
        Message.parent_id,
        Message.images,
        Message.is_active,
    ]
    column_filters = [Message.is_active]
    form = MessageForm

    async def on_model_change(
        self,
        data: dict[str, Any],
        model: Any,
        is_created: bool,
        request: Request,
    ) -> None:
        """Обрабатывает изменения модели сообщения в админке."""
        if data.get('parent_id') == 0:
            data['parent_id'] = None
        if 'images' in data:
            del data['images']

        files = await request.form()
        files = files.getlist('images')
        if files and len(files) > 10:
            raise ValueError('Можно загрузить не более 10 изображений.')
        images = []
        media_dir = 'src/uploads'
        for file in files:
            if hasattr(file, 'filename'):
                orig_filename = file.filename
                ext = os.path.splitext(orig_filename)[1]
                unique_filename = f'{uuid.uuid4().hex}{ext}'
                file_path = os.path.join(media_dir, unique_filename)
                async with aiofiles.open(file_path, 'wb') as buffer:
                    await buffer.write(await file.read())
                image = Image(filename=unique_filename)
                images.append(image)
        model.images = images
