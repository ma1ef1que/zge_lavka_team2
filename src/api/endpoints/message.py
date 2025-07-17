from fastapi import (
    APIRouter,
    Depends,
)
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.validators import validate_message_exists
from src.core.config import get_async_session
from src.core.security import require_manager_or_admin
from src.crud.message_crud import get_message_children
from src.exceptions import (
    MessageNotFoundHTTPException,
    ObjectNotFoundException,
)
from src.models.user import User
from src.schemas.message import MessageRead

router = APIRouter(prefix='/messages', tags=['Сообщения'])


@router.get('/{message_id}', response_model=MessageRead)
async def read_message_by_id(
    message_id: int,
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(require_manager_or_admin),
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
