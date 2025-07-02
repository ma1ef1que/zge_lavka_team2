from fastapi import Request
from passlib.hash import bcrypt
from sqladmin import ModelView

from src.admin.forms import MessageForm, UserForm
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
        if 'password' in data and data['password']:
            data['password'] = bcrypt.hash(data['password'])


class MessageAdmin(ModelView, model=Message):
    """Админ-класс для модели Message."""

    column_list = [Message.id, Message.title, Message.topic, Message.text]
    form_columns = [Message.title, Message.topic, Message.text]
    column_sortable_list = [Message.id, Message.title, Message.topic]
    form = MessageForm
