"""Модуль для заполнения базы данных тестовыми данными."""

import asyncio
import logging
import os
import sys

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '../..'),
    ),
)

from passlib.context import CryptContext
from sqlalchemy import select

from src.core.config import get_async_session
from src.models.message import Message
from src.models.user import User
from src.scripts.data.messages_data import MESSAGES_DATA
from src.scripts.data.users_data import USERS_DATA

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()],
)
logger = logging.getLogger(__name__)

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')


async def seed_database() -> None:
    """Заполняет базу данных тестовыми пользователями и сообщениями."""
    async for session in get_async_session():
        try:
            msg = 'Начало заполнения базы: %s пользователей, %s сообщений'
            logger.info(msg, len(USERS_DATA), len(MESSAGES_DATA))

            # Добавляем сообщения
            messages = []
            for message_data in MESSAGES_DATA:
                messages.append(Message(**message_data))

            session.add_all(messages)
            logger.debug(
                'Подготовлено %s сообщений для добавления',
                len(messages),
            )

            added_users = 0
            for user_data in USERS_DATA:
                stmt = select(User).where(
                    User.telegram_id == user_data['telegram_id'],
                )
                existing_user = await session.scalar(stmt)

                if not existing_user:
                    user = User(
                        telegram_id=user_data['telegram_id'],
                        username=user_data['username'],
                        role=user_data['role'].value,
                        password=pwd_context.hash(user_data['password']),
                    )
                    session.add(user)
                    added_users += 1
                    logger.debug(
                        'Добавлен пользователь: %s',
                        user_data['username'],
                    )
                else:
                    logger.debug(
                        'Пользователь уже существует: %s',
                        user_data['username'],
                    )

            await session.commit()
            logger.info(
                'Успешно добавлено: %s пользователей, %s сообщений',
                added_users,
                len(messages),
            )

        except Exception as e:
            await session.rollback()
            logger.error(
                'Ошибка при заполнении базы: %s',
                str(e),
                exc_info=True,
            )
            raise


if __name__ == '__main__':
    logger.info('Запуск скрипта заполнения базы данных')
    try:
        asyncio.run(seed_database())
    except Exception as e:
        logger.critical(
            'Критическая ошибка: %s',
            str(e),
            exc_info=True,
        )
        raise
    finally:
        logger.info('Завершение работы скрипта')
