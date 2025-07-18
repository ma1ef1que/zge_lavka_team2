from fastapi import Request
from sqlalchemy import select, update
from starlette.exceptions import HTTPException

from src.admin.forms import MessageForm
from src.admin.view.base import BaseAdminView
from src.models.message import Message


class MessageAdmin(BaseAdminView, model=Message):
    """Админ-класс для модели Message."""

    name = 'Сообщение'
    name_plural = 'Сообщения'
    identity = 'message'
    column_default_sort = [
        (Message.is_active, True),
        (Message.created_at, True),
    ]
    column_labels = {
        'title': 'Тема',
        'parent_id': 'Ответ',
        'text': 'Текст',
        'is_active': 'Активен',
    }
    column_list = [
        Message.title,
        Message.parent_id,
        Message.text,
        Message.is_active,
    ]
    column_details_list = [
        Message.title,
        Message.parent_id,
        Message.text,
        Message.images,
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
        Message.title,
        Message.parent_id,
        Message.is_active,
    ]
    column_filters = [Message.is_active]
    column_searchable_list = [Message.title]
    can_delete = True
    can_create = False
    form = MessageForm

    async def delete_model(self, request: Request, pk: int) -> None:
        """Удаляет сообщение по первичному ключу."""
        pk = int(pk)
        async with self.session_maker() as session:
            msg: Message | None = (
                (
                    await session.execute(
                        select(Message).where(Message.id == pk),
                    )
                )
                .scalars()
                .first()
            )
            if msg is None:
                raise HTTPException(status_code=404, detail='Not found')
            if not msg.is_active:
                request.session.setdefault('_messages', []).append(
                    {
                        'message': 'Сообщение уже удалено',
                        'category': 'warning',
                    },
                )
                return
            ids_to_disable = {msg.id}
            await session.execute(
                update(Message)
                .where(Message.id.in_(ids_to_disable))
                .values(is_active=False),
            )
            await session.commit()
        await self.on_model_delete(msg, request)
        await self.after_model_delete(msg, request)

    def is_action_allowed(self, request: Request, name: str) -> bool:
        """Определяет, разрешено ли действие для сообщений."""
        return True
