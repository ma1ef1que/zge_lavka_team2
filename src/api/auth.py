from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from passlib.hash import bcrypt
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from starlette.responses import Response
from starlette.status import HTTP_303_SEE_OTHER

from src.core.config import get_async_session
from src.models.user import User, UserRole

router = APIRouter(prefix='/admin/login', tags=['Пользователь'])
templates = Jinja2Templates(directory='src/web/templates')


@router.get("", response_class=HTMLResponse)
async def login_get(request: Request) -> Response:
    """Отображает страницу логина."""
    return templates.TemplateResponse(
        'login.html',
        {'request': request, 'error': None},
    )


@router.post("", response_class=HTMLResponse)
async def login_post(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    session: AsyncSession = Depends(get_async_session),
) -> Response:
    """Обрабатывает форму логина."""
    result = await session.execute(
        select(User).where(User.username == username),
    )
    user = result.scalar_one_or_none()
    if not user or not bcrypt.verify(password, user.password):
        error_message = 'Неверные имя пользователя или пароль'
        return templates.TemplateResponse(
            'login.html',
            {'request': request, 'error': error_message},
        )
    if user.role not in [UserRole.ADMIN, UserRole.MANAGER]:
        return templates.TemplateResponse(
            'login.html',
            {'request': request, 'error': 'Нет доступа'},
        )
    return RedirectResponse('/admin/', status_code=HTTP_303_SEE_OTHER)


@router.get('/admin/logout', include_in_schema=False)
async def custom_logout(request: Request) -> Response:
    """Очищает сессию пользователя и удаляет cookie при выходе из админки."""
    request.session.clear()
    response = RedirectResponse(url='/admin/login')
    response.delete_cookie('session', path='/')
    return response
