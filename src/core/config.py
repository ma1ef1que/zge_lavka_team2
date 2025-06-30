from pathlib import Path
from typing import AsyncGenerator

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

env_path = Path(__file__).parent.parent.parent / 'infra' / '.env'
load_dotenv(env_path, override=True)


class DatabaseSettings(BaseSettings):
    """Настройки подключения к PostgreSQL."""

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_SERVER: str = 'localhost'
    POSTGRES_PORT: str = '5432'

    class Config:
        """Конфигурация Pydantic для обработки настроек."""

        env_file = '.env'
        extra = 'ignore'
        case_sensitive = False


class Settings(BaseSettings):
    """Настройки подключения к боту и апи."""

    BOT_TOKEN: str
    API_HOST: str = '0.0.0.0'
    API_PORT: int = 8000

    model_config = SettingsConfigDict(env_file='.env')


db_settings = DatabaseSettings()
settings = Settings()


# Формирование URL с правильными именами полей
SQLALCHEMY_DATABASE_URL = (
    f'postgresql+asyncpg://{db_settings.POSTGRES_USER}:{db_settings.POSTGRES_PASSWORD}@'
    f'{db_settings.POSTGRES_SERVER}:{db_settings.POSTGRES_PORT}/{db_settings.POSTGRES_DB}'
)


# Создание асинхронного движка
engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    echo=True,  # Логирование SQL-запросов
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,  # Проверка соединения перед использованием
)


# Фабрика сессий
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Генератор асинхронных сессий для зависимостей FastAPI.

    Пример использования в FastAPI:

    @app.get("/")

    async def root(session: AsyncSession = Depends(get_async_session)):

    ...

    """
    async with AsyncSessionLocal() as session:
        try:
            yield session

            await session.commit()

        except Exception:
            await session.rollback()

            raise

        finally:
            await session.close()
