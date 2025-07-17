from fastapi import APIRouter, Depends, Form, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.config import get_async_session
from src.core.security import create_jwt_token, verify_password
from src.models.user import User

router = APIRouter()

ERROR_MESSAGE = 'Неверное имя пользователя или пароль'


@router.post('/login')
async def login(
    username: str = Form(...),
    password: str = Form(...),
    session: AsyncSession = Depends(get_async_session),
) -> dict[str, str]:
    """Аутентификация пользователя и выдача JWT токена."""
    result = await session.execute(
        select(User).where(User.username == username),
    )
    user = result.scalar_one_or_none()

    if not user or not verify_password(password, user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=ERROR_MESSAGE,
        )

    access_token = create_jwt_token(dict(sub=user.username))
    return dict(access_token=access_token, token_type='bearer')
