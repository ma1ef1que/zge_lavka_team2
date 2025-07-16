import asyncio

import aiohttp

from src.bot.api.token_manager import token_manager
from src.bot.config import config

URL_GET_USER = config.BASE_URL + '/users/by-telegram/{}'


async def get_user_by_telegram_id(
        telegram_id: int, timeout_seconds: float,
) -> dict | None:
    """Получает пользователя по Telegram ID с авторизацией."""
    token = await token_manager.get_token()
    headers = {'Authorization': f'Bearer {token}'}

    async with asyncio.timeout(timeout_seconds):
        async with aiohttp.ClientSession() as session:
            async with session.get(
                URL_GET_USER.format(telegram_id),
                headers=headers,
            ) as response:
                if response.status == 200:
                    return await response.json()
                return None
