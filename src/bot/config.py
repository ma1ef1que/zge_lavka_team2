from src.core.config import settings


class Config:
    """Конфигурационный файл для Телеграмм-бота."""

    BOT_TOKEN = settings.BOT_TOKEN
    BASE_URL = 'http://127.0.0.1:8000'
    BOT_SECRET = settings.BOT_SECRET


config = Config()
