from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.validators import validate_user_by_telegram_id
from src.core.config import get_async_session
from src.core.security import require_manager_or_admin
from src.exceptions import ObjectNotFoundException, UserNotFoundHTTPException
from src.models.user import User
from src.schemas.user import UserRead

router = APIRouter(prefix='/users', tags=['Users'])


@router.get('/by-telegram/{telegram_id}', response_model=UserRead)
async def read_user_by_telegram_id(
    telegram_id: int,
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(require_manager_or_admin),
) -> UserRead | Response:
    """Получает пользователя по telegram_id или возвращает ошибку 404."""
    try:
        return await validate_user_by_telegram_id(session, telegram_id)
    except ObjectNotFoundException:
        raise UserNotFoundHTTPException
