import os
from pathlib import Path
from typing import AsyncGenerator

from dotenv import load_dotenv
from fastapi.templating import Jinja2Templates
from pydantic_settings import BaseSettings
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

env_path = Path(__file__).parent.parent.parent / 'infra' / '.env'
load_dotenv(env_path, override=True)

templates = Jinja2Templates(directory='src/templates')


class DatabaseSettings(BaseSettings):
    """Настройки подключения к PostgreSQL."""

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_SERVER: str = 'localhost'
    POSTGRES_PORT: str = '5432'


class Settings(BaseSettings):
    """Настройки подключения к боту и апи."""

    API_HOST: str = '127.0.0.1'
    API_PORT: int = 8000
    UPLOADS: str = 'src/uploads/'  # путь к папке загрузок
    URL_UPLOADS: str = 'http://127.0.0.1:8000/uploads/'
    ADMIN_TEMPLATES_DIR: str = 'src/templates'
    SECRET_KEY: str = 'secret-key'
    # БОТ
    BOT_NAME: str
    BOT_TOKEN: str
    # JWT
    JWT_SECRET_KEY: str = SECRET_KEY
    JWT_ALGORITHM: str = 'HS256'
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    # Автозаполнение БД
    ADMIN_NAME: str = 'admin'
    ADMIN_PASSWORD: str = 'admin123'
    ADMIN_TELEGRAM_ID: int | None = None
    TEST: bool = False


db_settings = DatabaseSettings()
settings = Settings()

os.makedirs(settings.UPLOADS, exist_ok=True)


SQLALCHEMY_DATABASE_URL = (
    f'postgresql+asyncpg://{db_settings.POSTGRES_USER}:{db_settings.POSTGRES_PASSWORD}@'
    f'{db_settings.POSTGRES_SERVER}:{db_settings.POSTGRES_PORT}/{db_settings.POSTGRES_DB}'
)


engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
)


AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Генератор асинхронных сессий для зависимостей FastAPI."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()
