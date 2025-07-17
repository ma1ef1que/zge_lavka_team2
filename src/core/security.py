from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt import PyJWTError, decode
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.config import get_async_session, settings
from src.models.user import User, UserRole

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/login')

INVALID_TOKEN = 'Неверный токен'
TOKEN_VALIDATION_FAILED = 'Не удалось проверить токен'
USER_NOT_FOUND = 'Пользователь не найден'
ACCESS_DENIED = 'Доступ запрещен'


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверяет соответствие пароля и хеша."""
    try:
        return bcrypt.checkpw(
            plain_password.encode('utf-8'),
            hashed_password.encode('utf-8'),
        )
    except ValueError:
        return False


def get_password_hash(password: str) -> str:
    """Генерирует хеш пароля."""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode(
        'utf-8',
    )


def create_jwt_token(
    data: dict,
    expires_delta: timedelta | None = None,
) -> str:
    """Создает JWT токен с указанными данными."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta
        or timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({'exp': expire})
    return jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
) -> User:
    """Возвращает текущего аутентифицированного пользователя."""
    try:
        payload = decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )
        username: str = payload.get('sub')
        if not username:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=INVALID_TOKEN,
            )
    except PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=TOKEN_VALIDATION_FAILED,
        )

    result = await session.execute(
        select(User).where(User.username == username),
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=USER_NOT_FOUND,
        )
    return user


def require_manager_or_admin(user: User = Depends(get_current_user)) -> User:
    """Проверяет, что пользователь - менеджер или администратор."""
    if (
        user.role not in [UserRole.ADMIN, UserRole.MANAGER]
        or not user.is_active
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=ACCESS_DENIED,
        )
    return user
