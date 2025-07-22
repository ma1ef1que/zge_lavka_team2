import time
from typing import Optional

import aiohttp

from src.bot.config import config

TOKEN_FETCH_ERROR = 'Не удалось получить JWT токен'
TOKEN_LIFETIME_SECONDS = (config.JWT_ACCESS_TOKEN_EXPIRE_MINUTES - 5) * 60
LOGIN_BOT = dict(
    username=config.BOT_NAME,
    password=config.BOT_TOKEN,
)


class BotTokenManager:
    """Управление JWT-токеном бота: получение, хранение и обновление."""

    def __init__(self) -> None:
        """Инициализирует менеджер токенов с пустыми значениями."""
        self.token: Optional[str] = None
        self.expiration_time: float = 0.0

    async def fetch_token(self) -> None:
        """Запрашивает JWT-токен с сервера API через форму авторизации."""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f'{config.DOMAIN_NAME}/login',
                data=LOGIN_BOT,
            ) as response:
                if response.status != 200:
                    raise Exception(f'{TOKEN_FETCH_ERROR}: {response.status}')
                data = await response.json()
                self.token = data['access_token']
                self.expiration_time = time.time() + TOKEN_LIFETIME_SECONDS

    async def get_token(self) -> str:
        """Возвращает/обновляет токен."""
        if not self.token or time.time() >= self.expiration_time:
            await self.fetch_token()
        return self.token


token_manager = BotTokenManager()
