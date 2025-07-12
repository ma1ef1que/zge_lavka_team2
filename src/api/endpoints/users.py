# from fastapi import APIRouter, Depends
# from sqlalchemy.ext.asyncio import AsyncSession

# from src.core.config import get_async_session
# from src.crud.user_crud import UserCRUD

# router = APIRouter(prefix='/users', tags=['Пользователи'])


# @router.get('', summary='Получение всех пользователей')
# async def get_all_users() -> None:
#     """Отдает всех пользователей из БД."""
#     ...
from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.validators import validate_user_by_telegram_id
from src.core.config import get_async_session
from src.schemas.user import UserRead

router = APIRouter(prefix='/users', tags=['Users'])


@router.get('/by-telegram/{telegram_id}', response_model=UserRead)
async def read_user_by_telegram_id(
    telegram_id: int,
    db: AsyncSession = Depends(get_async_session),
) -> UserRead | Response:
    """Получает пользователя по telegram_id или возвращает ошибку 404."""
    return await validate_user_by_telegram_id(db, telegram_id)
