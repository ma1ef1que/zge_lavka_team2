# from src.crud.base_crud import BaseCRUD
# from src.models.user import User


# class UserCRUD(BaseCRUD):
#     """User CRUD операции."""

#     model = User


# """Пример эндпоинта
# @router.post("/user", summary="Добавление пользователя")
# async def create_user(session, data: BaseModel - pydantic схема):
#     user = await UserCRUD(session).create_user(data)
#     return user"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.user import User


async def get_user_by_telegram_id(
    session: AsyncSession, telegram_id: int,
) -> User | None:
    """Получить активного пользователя по telegram_id."""
    result = await session.execute(
        select(User).where(
            User.telegram_id == telegram_id,
            User.is_active,
        ),
    )
    return result.scalar_one_or_none()
