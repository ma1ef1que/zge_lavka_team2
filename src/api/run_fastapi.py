import logging
from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from src.admin.auth import CustomAdmin, CustomAuth
from src.admin.view.image import ImageAdmin
from src.admin.view.message import MessageAdmin

# from src.admin.user_admin import ImageAdmin, MessageAdmin, UserAdmin
from src.admin.view.user import UserAdmin
from src.api.routes import main_router
from src.core.config import engine, get_async_session, settings
from src.core.init_data import init_first_message, init_first_superuser

logger = logging.getLogger('uvicorn')
logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Асинхронный менеджер управления жизненным циклом приложения."""
    session_gen = get_async_session()
    session = await anext(session_gen)
    try:
        logger.info('Запуск приложения и инициализация')
        await init_first_message(session)
        await init_first_superuser(session)
    except Exception as e:
        logger.exception(f'Ошибка при инициализации: {e}')
        raise
    yield
    logger.info('Приложение завершает работу')
    await session.close()


app = FastAPI(lifespan=lifespan)
app.add_middleware(SessionMiddleware, secret_key='secret-key', path='/')

# Media для изображений
app.mount('/uploads', StaticFiles(directory=settings.UPLOADS), name='uploads')

app.include_router(main_router)

# SQLAdmin с авторизацией
admin = CustomAdmin(
    app,
    engine,
    authentication_backend=CustomAuth(secret_key='secret-key'),
    templates_dir='src/templates',
)

admin.add_view(UserAdmin)
admin.add_view(MessageAdmin)
admin.add_view(ImageAdmin)
