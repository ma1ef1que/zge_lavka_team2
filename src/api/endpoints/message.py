from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.config import get_async_session
from src.crud.message_crud import MessageCRUD
from src.exceptions import (
        MessageNotFoundHTTPException,
        ObjectNotFoundException,
)

router = APIRouter(prefix="/messages", tags=["Сообщения"])


@router.get("", summary="Получение все сообщений из БД")
async def get_all_messages(
        session: AsyncSession = Depends(get_async_session)) -> dict:
        """Получение всех сообщений из БД."""
        messages = await MessageCRUD(session).get_all()
        return {"status": "Ok", "messages": messages}


@router.get("/{message_id}", summary="Получение сообщения по ID")
async def get_one_messages(
        message_id: int,
        session: AsyncSession = Depends(get_async_session)) -> dict:
        """Получение сообщения из БД по id."""
        try:
            message = await MessageCRUD(session).get_one(id=message_id)
        except ObjectNotFoundException:
            raise MessageNotFoundHTTPException
        return {"status": "Ok", "messages": message}
