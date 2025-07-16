from typing import Any

from fastapi import HTTPException, Request, status
from sqlalchemy import select

from src.admin.constants import (
    MESSAGE_TITLE_EXISTS,
    ONLY_ADMIN_CHANGE,
    ONLY_ADMIN_DELETE,
    USER_ALREADY_EXISTS,
    USER_TELEGRAM_ID_EXISTS,
)
from src.models.message import Message
from src.models.user import User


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


async def validate_unique_user(
    session: Any,
    username: str = None,
    telegram_id: int = None,
    exclude_id: int = None,
) -> None:
    """Проверяет уникальность username и telegram_id.

    exclude_id — id пользователя, которого редактируем
    (чтобы не ругаться на самого себя).
    """
    if username:
        q = select(User).where(User.username == username)
        if exclude_id:
            q = q.where(User.id != exclude_id)
        result = await session.execute(q)
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=USER_ALREADY_EXISTS,
            )
    if telegram_id:
        q = select(User).where(User.telegram_id == telegram_id)
        if exclude_id:
            q = q.where(User.id != exclude_id)
        result = await session.execute(q)
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=USER_TELEGRAM_ID_EXISTS,
            )


def validate_admin_change(request: Request) -> None:
    """Разрешает изменение пользователя только админу."""
    if request.session.get('role') != 'admin':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=ONLY_ADMIN_CHANGE,
        )


def validate_admin_delete(request: Request) -> None:
    """Разрешает удаление пользователя только админу."""
    if request.session.get('role') != 'admin':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=ONLY_ADMIN_DELETE,
        )
