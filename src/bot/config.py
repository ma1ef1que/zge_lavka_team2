from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

env_path = Path(__file__).parent.parent.parent / 'infra' / '.env'
load_dotenv(env_path, override=True)


class Settings(BaseSettings):
    """Конфигурационный файл для Телеграмм-бота."""

    BOT_TOKEN: str
    BOT_NAME: str
    BASE_URL: str = 'http://127.0.0.1:8000'
    DOMAIN_NAME: str = 'http://127.0.0.1:8000'
    REDIS_SERVER: str = '127.0.0.1'
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int


config = Settings()
