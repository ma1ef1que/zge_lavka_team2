from typing import Any

from fastapi import HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.constants import (
    ALLOWED_IMAGE_TYPES,
    IMAGE_SIZE_ERROR,
    IMAGE_TYPE_ERROR,
    MAX_IMAGE_SIZE,
    MESSAGE_TITLE_EXISTS,
)
from src.crud.message_crud import get_message_by_id
from src.crud.user_crud import get_user_by_telegram_id
from src.exceptions import ObjectNotFoundException
from src.models.message import Message
from src.schemas.message import MessageRead
from src.schemas.user import UserRead


async def validate_images(images: list[UploadFile]) -> None:
    """Проверяет список загружаемых файлов-изображений.

    - Разрешённые форматы: JPG, PNG, WEBP
    - Максимальный размер: 5 МБ
    """
    for image in images:
        if not image.filename:
            continue
        if image.content_type not in ALLOWED_IMAGE_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=IMAGE_TYPE_ERROR,
            )
        contents = await image.read()
        if len(contents) > MAX_IMAGE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=IMAGE_SIZE_ERROR,
            )
        image.file.seek(0)


async def validate_unique_message_title(
    session: Any,
    title: str,
    exclude_id: int = None,
) -> None:
    """Проверяет уникальность title у Message.

    exclude_id — id сообщения, которое редактируется
    (чтобы не ругаться на самого себя).
    """
    q = select(Message).where(Message.title == title)
    if exclude_id:
        q = q.where(Message.id != exclude_id)
    result = await session.execute(q)
    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=MESSAGE_TITLE_EXISTS,
        )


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
