from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from src.crud.message_crud import get_message_by_id
from src.crud.user_crud import get_user_by_telegram_id
from src.models.message import Message
from src.models.user import User


async def validate_message_exists(
    session: AsyncSession,
    message_id: int,
) -> Message:
    """Проверить существование активного сообщения по ID."""
    message = await get_message_by_id(session, message_id)
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Сообщение не найдено',
        )
    return message


async def validate_user_by_telegram_id(
    db: AsyncSession, telegram_id: int,
) -> User:
    """Проверить существование и активность пользователя по telegram_id."""
    user = await get_user_by_telegram_id(db, telegram_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Пользователь не найден или неактивен',
        )
    return user
