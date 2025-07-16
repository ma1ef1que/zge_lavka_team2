from fastapi import (
    APIRouter,
    Depends,
)
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.validators import validate_message_exists
from src.core.auth import verify_bot_token
from src.core.config import get_async_session
from src.crud.message_crud import get_message_children
from src.exceptions import (
    MessageNotFoundHTTPException,
    ObjectNotFoundException,
)
from src.schemas.message import MessageRead
from src.schemas.tokens import BotTokenPayload

router = APIRouter(prefix='/messages', tags=['Сообщения'])


@router.get('/{message_id}', response_model=MessageRead)
async def read_message_by_id(
    message_id: int,
    session: AsyncSession = Depends(get_async_session),
    token_payload: BotTokenPayload = Depends(verify_bot_token),
) -> MessageRead:
    """Получить сообщение по ID с загруженными активными дочерними сообщениями.

    Выбрасывает 404, если сообщение не найдено или неактивно.
    """
    try:
        message = await validate_message_exists(session, message_id)
    except ObjectNotFoundException:
        raise MessageNotFoundHTTPException
    message.children = await get_message_children(session, message_id)
    return message
