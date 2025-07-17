import logging
from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI

from src.core.config import get_async_session, settings
from src.core.init_data import (
    init_first_bot,
    init_first_message,
    init_first_superuser,
    seed_test_data,
)

logger = logging.getLogger('uvicorn')


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Асинхронный менеджер управления жизненным циклом приложения."""
    session_gen = get_async_session()
    session = await anext(session_gen)

    try:
        logger.info('Запуск приложения и инициализация')
        await init_first_message(session)
        await init_first_superuser(session)
        await init_first_bot(session)
        if settings.TEST:
            await seed_test_data(session)
    except Exception as e:
        logger.exception(f'Ошибка при инициализации: {e}')
        raise
    yield
