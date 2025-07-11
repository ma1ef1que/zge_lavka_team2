
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.config import get_async_session
from src.crud.user_crud import UserCRUD
from src.exceptions import ObjectNotFoundException, UserNotFoundHTTPException
from src.schemas.user import UserResponse, UserUpdateTelegramId

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.get("", summary="Получение всех пользователей")
async def get_all_users(
    session: AsyncSession = Depends(get_async_session),
) -> list[UserResponse]:
    """Возвращает всех пользователей из БД."""
    return await UserCRUD(session).get_all()


@router.get(
    "/{input_data}",
    summary="Получение пользователя по Telegram ID или по Username")
async def get_user_by_telegram_id_or_by_username(
    input_data: int | str,
    session: AsyncSession = Depends(get_async_session),
) -> UserResponse:
    """Возвращает пользователя из БД по Telegram ID или по Username."""
    if input_data.isdigit():
        input_data = int(input_data)
    try:
        if isinstance(input_data, int):
            user = await UserCRUD(session).get_one(
                telegram_id=input_data)
        else:
            user = await UserCRUD(session).get_one(
                username=input_data)
        return user
    except ObjectNotFoundException:
        raise UserNotFoundHTTPException


@router.patch(
    "/{user_id}",
    summary="Изменение/добавление Telegram ID пользователя")
async def change_or_add_telegram_id(
        user_id: int,
        new_telegram_id: UserUpdateTelegramId,
        session: AsyncSession = Depends(get_async_session),
) -> UserResponse:
    """Возвращает пользователя из БД c измененным Telegram ID."""
    return await UserCRUD(session).edit(
        new_telegram_id,
        id=user_id,
        exclude_unset=True)
