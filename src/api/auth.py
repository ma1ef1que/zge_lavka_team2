from fastapi import APIRouter, Depends, Form, Request, status
from fastapi.responses import JSONResponse, RedirectResponse, Response
from passlib.hash import bcrypt
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.core.config import get_async_session
from src.models.user import User, UserRole

router = APIRouter(prefix='/admin/login', tags=['Пользователь'])


@router.get('')
async def login_get() -> dict:
    """Заглушка для GET /admin/login — можно вернуть описание или статус."""
    return {'message': 'login page'}


@router.post('')
async def login_post(
    username: str = Form(...),
    password: str = Form(...),
    session: AsyncSession = Depends(get_async_session),
) -> JSONResponse:
    """Обрабатывает форму логина и возвращает JSON."""
    result = await session.execute(
        select(User).where(User.username == username),
    )
    user = result.scalar_one_or_none()
    if not user or not bcrypt.verify(password, user.password):
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={'error': 'Неверные имя пользователя или пароль'},
        )
    if user.role not in [UserRole.ADMIN, UserRole.MANAGER]:
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={'error': 'Нет доступа'},
        )
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            'message': 'Успешный вход',
            'role': user.role,
            'user_id': user.id,
        },
    )


@router.get('/admin/logout', include_in_schema=False)
async def custom_logout(request: Request) -> Response:
    """Очищает сессию пользователя и удаляет cookie при выходе из админки."""
    request.session.clear()
    response = RedirectResponse(url='/admin/login')
    response.delete_cookie('session', path='/')
    return response
