from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.config import get_async_session
from src.crud.message_crud import MessageCRUD
from src.exceptions import (
    MessageNotFoundHTTPException,
    ObjectNotFoundException,
)
from src.schemas.message import MessageBase, MessageResponse, MessageUpdate

router = APIRouter(prefix="/messages", tags=["Сообщения"])


@router.get("", summary="Получение всех сообщений из БД")
async def get_all_messages(
        session: AsyncSession = Depends(get_async_session))\
        -> dict[str, str | list[MessageResponse]]:
    """Получение всех сообщений из БД."""
    messages = await MessageCRUD(session).get_all()
    return {"status": "Ok", "messages": messages}


@router.get("/{message_id}", summary="Получение сообщения по ID")
async def get_one_message(
        message_id: int = Path(description="Введите id сообщения"),
        session: AsyncSession = Depends(get_async_session))\
        -> dict[str, str | MessageResponse]:
    """Получение сообщения из БД по id."""
    try:
        message = await MessageCRUD(session).get_one(id=message_id)
    except ObjectNotFoundException:
        raise MessageNotFoundHTTPException
    return {"status": "Ok", "messages": message}


@router.post("", summary="Создание сообщения")
async def create_message(
        data: MessageBase,
        session: AsyncSession = Depends(get_async_session))\
        -> dict[str, str | MessageResponse]:
    """Создание объекта сообщения в БД."""
    message = await MessageCRUD(session).create(data)
    return {"status": "Ok", "messages": message}


@router.patch(
    "/{message_id}", summary="Частичное изменение сообщения по ID")
async def partial_change_message(
        data: MessageUpdate,
        session: AsyncSession = Depends(get_async_session),
        message_id: int = Path(description="Введите id сообщения"),
)-> dict:
    """Изменение объекта сообщения из БД."""
    await MessageCRUD(session).edit(data, exclude_unset=True, id=message_id)
    return {"status": "Ok"}
