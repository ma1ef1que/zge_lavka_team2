from sqladmin import ModelView

from src.models.message import Message
from src.models.user import User


class UserAdmin(ModelView, model=User):
    """Админ-класс для модели User."""

    column_list = [User.id, User.username, User.role]
    form_columns = [
        User.username,
        # User.password_hash,
        User.role,
        ]
    column_sortable_list = [User.id, User.role]

    # async def on_model_change(
    #     self,
    #     data: dict,
    #     model: User,
    #     is_created: bool,
    #     request: Request,
    # ) -> None:
    #     """Хеширует пароль при создании или изменении пользователя."""
    #     if 'password_hash' in data and data['password_hash']:
    #         data['password_hash'] = bcrypt.hash(data['password_hash'])


class MessageAdmin(ModelView, model=Message):
    """Админ-класс для модели Message."""

    column_list = [Message.id, Message.text]#, Message.user_id]
    form_columns = [Message.text]#, Message.user_id]
    column_sortable_list = [Message.id]#, Message.user_id]
