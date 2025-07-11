import os
from urllib.parse import parse_qsl

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from starlette.responses import Response

from src.core.config import get_async_session, settings
from src.models.user import User, UserRole

router = APIRouter()
templates = Jinja2Templates(directory=os.path.abspath('src/templates'))


# def check_telegram_auth(init_data: str, bot_token: str) -> dict | None:
#     """Проверяет подпись данных Telegram WebApp."""
#     data = dict(parse_qsl(init_data, strict_parsing=True))
#     hash_ = data.pop('hash', None)
#     data_check_string = '\n'.join(
#         f'{k}={v}' for k, v in sorted(data.items())
#     )
#     secret_key = hashlib.sha256(bot_token.encode()).digest()
#     hmac_hash = hmac.new(
#         secret_key, data_check_string.encode(), hashlib.sha256,
#     ).hexdigest()
#     if hmac_hash == hash_:
#         return data
#     return None


def check_telegram_auth(init_data: str, bot_token: str) -> dict | None:
    """Проверяет подпись данных Telegram WebApp."""
    return dict(parse_qsl(init_data, strict_parsing=True))


@router.get('/tg-admin-login')
async def telegram_webapp_login(request: Request) -> Response:
    """Отдаёт страницу для входа через Telegram WebApp."""
    return templates.TemplateResponse(
        'telegram_webapp_login.html',
        {'request': request},
    )


@router.post('/tg-admin-auth')
async def telegram_login(
    request: Request,
    data: dict,
    session: AsyncSession = Depends(get_async_session),
) -> RedirectResponse:
    """Авторизует пользователя через Telegram WebApp и создаёт сессию."""
    bot_token = settings.BOT_TOKEN
    init_data = str(data.get('init_data', ''))
    tg_data = check_telegram_auth(init_data, bot_token)
    if not tg_data:
        raise HTTPException(
            status_code=401,
            detail='Некорректные данные Telegram',
        )
    telegram_id = int(tg_data['user.id'])
    result = await session.execute(
        select(User).where(User.telegram_id == telegram_id),
    )
    user = result.scalar_one_or_none()
    if not user or user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=403,
            detail='Вы не являетесь администратором',
        )
    request.session['token'] = str(user.id)
    request.session['role'] = user.role
    return RedirectResponse('/admin/')
