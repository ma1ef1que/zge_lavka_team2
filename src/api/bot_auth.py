import os

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from src.core.auth import create_bot_token

router = APIRouter()


class BotAuthRequest(BaseModel):
    """Секрет от Бота."""

    secret: str


@router.post('/bot/token')
def get_bot_token(request: BotAuthRequest) -> dict:
    """Получение токена."""
    if request.secret != os.getenv('BOT_SECRET', 'telegram_secret'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid secret",
        )
    return {
        'access_token': create_bot_token(),
        'token_type': 'bearer',
    }
