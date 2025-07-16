import time
from typing import Optional

import aiohttp

from src.bot.config import config

TOKEN_LIFETIME_MINUTES = 25 * 60
TOKEN_FETCH_ERROR = 'Не удалось получить JWT токен'


class BotTokenManager:
    """Управление JWT-токеном бота: получение, хранение и обновление."""

    def __init__(self) -> None:
        """Инициализирует менеджер токенов с пустыми значениями."""
        self.token: Optional[str] = None
        self.expiration_time: float = 0.0

    async def fetch_token(self) -> None:
        """Запрашивает новый JWT-токен с сервера API."""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f'{config.BASE_URL}/bot/token',
                json={'secret': config.BOT_SECRET},
            ) as response:
                if response.status != 200:
                    raise Exception('Не удалось получить jwt токен')
                data = await response.json()
                self.token = data['access_token']
                self.expiration_time = time.time() + TOKEN_LIFETIME_MINUTES

    async def get_token(self) -> str:
        """Возвращает текущий валидный токен.

        При необходимости обновляет токен.
        """
        if not self.token or time.time() >= self.expiration_time:
            await self.fetch_token()
        return self.token


token_manager = BotTokenManager()
