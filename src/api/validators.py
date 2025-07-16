from sqlalchemy.ext.asyncio import AsyncSession

from src.crud.message_crud import get_message_by_id
from src.crud.user_crud import get_user_by_telegram_id
from src.exceptions import ObjectNotFoundException
from src.schemas.message import MessageRead
from src.schemas.user import UserRead


async def validate_message_exists(
    session: AsyncSession,
    message_id: int,
) -> MessageRead:
    """Проверить существование активного сообщения по ID."""
    message = await get_message_by_id(session, message_id)
    if not message:
        raise ObjectNotFoundException
    return MessageRead.model_validate(message, from_attributes=True)


async def validate_user_by_telegram_id(
    session: AsyncSession,
    telegram_id: int,
) -> UserRead:
    """Проверить существование и активность пользователя по telegram_id."""
    user = await get_user_by_telegram_id(session, telegram_id)
    if not user:
        raise ObjectNotFoundException
    return user
