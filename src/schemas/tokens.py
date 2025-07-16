from datetime import datetime

from pydantic import BaseModel


class BotTokenPayload(BaseModel):
    """Токен для Telegram BOT."""

    sub: str
    exp: datetime
