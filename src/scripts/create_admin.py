import os
import sys

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '../..'),
    ),
)

import asyncio

from passlib.hash import bcrypt
from sqlalchemy.future import select

from src.core.config import get_async_session
from src.models.user import User, UserRole


async def create_admin() -> None:
    """Создаёт пользователя-админа, если его ещё нет."""
    async for session in get_async_session():
        result = await session.execute(
            select(User).where(User.username == 'admin'),
        )
        exists = result.scalar_one_or_none()
        if exists:
            print('Admin user already exists.')
            return
        admin = User(
            username='admin',
            password=bcrypt.hash('admin123'),
            role=UserRole.ADMIN.value,
            telegram_id=1,
        )
        session.add(admin)
        await session.commit()
        print('Admin created!')


if __name__ == '__main__':
    asyncio.run(create_admin())
