from fastapi import Request
from passlib.hash import bcrypt
from sqladmin import ModelView

from src.admin.forms import MessageForm, UserForm
from src.admin.validators import validate_admin_change, validate_admin_delete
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
        Message.images,
    ]
    form_columns = [
        Message.title,
        Message.parent_id,
        Message.text,
        Message.images,
    ]
    column_sortable_list = [
        Message.id,
        Message.title,
        Message.parent_id,
        Message.images,
    ]
    form = MessageForm
