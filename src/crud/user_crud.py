from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.user import User
from src.schemas.user import UserRead


async def get_user_by_telegram_id(
    session: AsyncSession,
    telegram_id: int,
) -> UserRead | None:
    """Получить активного пользователя по telegram_id."""
    result = await session.execute(
        select(User).where(
            User.telegram_id == telegram_id,
            User.is_active,
        ),
    )
    return result.scalar_one_or_none()
