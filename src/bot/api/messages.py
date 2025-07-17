import httpx
from aiogram import Bot

from src.bot.api.token_manager import token_manager
from src.bot.config import config
from src.schemas.message import MessageRead

MESSAGE_DETAIL_URL = config.BASE_URL + '/messages/{message_id}'


async def get_message(
    chat_id: int,
    bot: Bot,
    message_id: int,
    page: int = 0,
) -> MessageRead | None:
    """Получает и отправляет сообщение пользователю."""
    token = await token_manager.get_token()
    headers = {
        'Authorization': f'Bearer {token}',
    }
    async with httpx.AsyncClient() as client:
        detail_url = MESSAGE_DETAIL_URL.format(
            base=config.BASE_URL,
            message_id=message_id,
        )
        response = await client.get(detail_url, headers=headers)
        response.raise_for_status()
        return MessageRead(**response.json())
