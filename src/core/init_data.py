import logging

import bcrypt
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Message, User, UserRole

logger = logging.getLogger('uvicorn')


async def init_first_message(session: AsyncSession) -> None:
    """Создать первое сообщение."""
    result = await session.execute(select(Message).where(Message.id == 1))
    existing_message = result.scalar_one_or_none()
    if existing_message is None:
        first_message = Message(
            id=1,
            title='Первое системное сообщение',
            text='Это автоматически созданное системное сообщение',
            parent_id=None,
        )
        session.add(first_message)
        await session.execute(
            text('ALTER SEQUENCE message_id_seq RESTART WITH 20'),
        )
        await session.commit()
        logger.info('Создано первое системное сообщение с id=1')
    else:
        logger.info('Сообщение с id=1 уже существует')


async def init_first_superuser(session: AsyncSession) -> None:
    """Создать первого суперпользователя."""
    result = await session.execute(
        select(User).where(User.username == 'admin'),
    )
    password = 'admin123'.encode('utf-8')
    hashed_password = bcrypt.hashpw(password, bcrypt.gensalt())
    existing_user = result.scalar_one_or_none()
    if existing_user is None:
        password = 'admin123'.encode('utf-8')
        hashed_password = bcrypt.hashpw(password, bcrypt.gensalt())
        superuser = User(
            username='admin',
            password=hashed_password.decode('utf-8'),
            role=UserRole.ADMIN,
            telegram_id=None,
        )
        session.add(superuser)
        await session.commit()
        logger.info('Создан первый суперпользователь admin')
    else:
        logger.info('Суперпользователь admin@example.com уже существует')
