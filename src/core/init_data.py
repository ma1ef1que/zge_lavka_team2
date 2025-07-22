import logging

import bcrypt
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.config import settings
from src.core.test_data.messages_data import MESSAGES_DATA
from src.core.test_data.users_data import USERS_DATA
from src.models import Message, User, UserRole

logger = logging.getLogger('uvicorn')

FIRST_MESSAGE_CREATED = 'Создано первое системное сообщение с id=1'
FIRST_MESSAGE_EXISTS = 'Сообщение с id=1 уже существует'
USER_CREATED = 'Пользователь {username} создан с ролью {role}'
USER_EXISTS = 'Пользователь {username} уже существует'
FIRST_MESSAGE_TEXT = (
    '👋 Привет! Я помогу с кадровыми вопросами,'
    ' оформлением документов и организационными моментами.'
    ' Чем могу помочь? Выберите вариант:'
)
FIRST_MESSAGE_TITLE = 'Я ваш HR-ассистент'


async def init_first_message(session: AsyncSession) -> None:
    """Создать первое сообщение."""
    result = await session.execute(select(Message).where(Message.id == 1))
    existing_message = result.scalar_one_or_none()
    if existing_message is None:
        first_message = Message(
            id=1,
            title=FIRST_MESSAGE_TITLE,
            text=FIRST_MESSAGE_TEXT,
            parent_id=None,
        )
        session.add(first_message)
        await session.execute(
            text('ALTER SEQUENCE message_id_seq RESTART WITH 2'),
        )
        await session.commit()
        logger.info(FIRST_MESSAGE_CREATED)
    else:
        logger.info(FIRST_MESSAGE_EXISTS)


async def create_user_if_not_exists(
    session: AsyncSession,
    username: str,
    password: str,
    role: UserRole,
    telegram_id: int | None = None,
) -> None:
    """Создать пользователя, если он не существует."""
    result = await session.execute(
        select(User).where(User.username == username),
    )
    existing_user = result.scalar_one_or_none()
    if existing_user is None:
        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt(),
        ).decode()
        user = User(
            username=username,
            password=hashed_password,
            role=role,
            telegram_id=telegram_id,
        )
        session.add(user)
        await session.commit()
        logger.info(USER_CREATED.format(username=username, role=role))
    else:
        logger.info(USER_EXISTS.format(username=username))


async def init_first_superuser(session: AsyncSession) -> None:
    """Создать первого суперпользователя."""
    await create_user_if_not_exists(
        session=session,
        username=settings.ADMIN_NAME,
        password=settings.ADMIN_PASSWORD,
        role=UserRole.ADMIN,
        telegram_id=settings.ADMIN_TELEGRAM_ID,
    )


async def init_first_bot(session: AsyncSession) -> None:
    """Создать телеграм бота системного бота."""
    await create_user_if_not_exists(
        session=session,
        username=settings.BOT_NAME,
        password=settings.BOT_TOKEN,
        role=UserRole.ADMIN,
        telegram_id=None,
    )


async def seed_test_data(session: AsyncSession) -> None:
    """Заполнить базу тестовыми данными."""
    logger.info('Начало заполнения тестовыми данными')

    result = await session.execute(select(Message.title))
    existing_titles = {title for (title,) in result.all()}

    new_messages = [
        Message(**data)
        for data in MESSAGES_DATA
        if data['title'] not in existing_titles
    ]

    if new_messages:
        session.add_all(new_messages)
        logger.info('Добавлено %d тестовых сообщений', len(new_messages))
    else:
        logger.info('Нет новых сообщений для добавления')

    added_users = 0
    for user in USERS_DATA:
        existing_user = await session.scalar(
            select(User).where(User.username == user['username']),
        )
        if not existing_user:
            await create_user_if_not_exists(
                session=session,
                username=user['username'],
                password=user['password'],
                role=user['role'],
                telegram_id=user['telegram_id'],
            )
            added_users += 1
    logger.info('Добавлено %d тестовых пользователей', added_users)
    await session.execute(
        text('ALTER SEQUENCE message_id_seq RESTART WITH 32'),
    )
    await session.commit()
