import os
from datetime import datetime, timedelta

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import PyJWTError

from src.schemas.tokens import BotTokenPayload

SECRET_KEY = os.getenv('BOT_JWT_SECRET', 'supersecretkey')
ALGORITHM = 'HS256'
TOKEN_EXPIRE_MINUTES = 30

security = HTTPBearer()


def create_bot_token(bot_id: str = 'telegram_bot') -> str:
    """Генерация токена."""
    expire = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    payload = {
        'sub': bot_id,
        'exp': expire,
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_bot_token(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> BotTokenPayload:
    """Проверка токена."""
    token = credentials.credentials
    try:
        payload_data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        payload = BotTokenPayload(**payload_data)
        if payload.sub != 'telegram_bot':
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail='Invalid bot token',
            )
        return payload
    except PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Token is invalid or expired',
        )
