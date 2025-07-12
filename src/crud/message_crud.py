# from src.crud.base_crud import BaseCRUD
# from src.models.message import Message
# from src.schemas.message import MessageResponse


# class MessageCRUD(BaseCRUD):
#     """Message CRUD."""

#     model = Message
#     schema = MessageResponse

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.models.message import Message


async def get_message_by_id(
    db: AsyncSession, message_id: int,
) -> Message | None:
    """Получить активное сообщение по ID с изображениями."""
    result = await db.execute(
        select(Message)
        .options(selectinload(Message.images))
        .where(Message.id == message_id, Message.is_active),
    )
    return result.scalar_one_or_none()


async def get_message_children(
    db: AsyncSession, parent_id: int,
) -> list[Message]:
    """Получить активные дочерние сообщения с изображениями."""
    result = await db.execute(
        select(Message)
        .options(selectinload(Message.images))
        .where(Message.parent_id == parent_id, Message.is_active),
    )
    return result.scalars().all()
