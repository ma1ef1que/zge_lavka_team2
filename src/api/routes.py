from fastapi import APIRouter, Request, status
from fastapi.responses import RedirectResponse

from src.api.bot_auth import router as bot_auth_router
from src.api.endpoints.admin import router as admin_router
from src.api.endpoints.message import router as router_message
from src.api.endpoints.users import router as router_user
from src.api.telegram_webapp import router as telegram_webapp_router

main_router = APIRouter()
main_router.include_router(admin_router)
main_router.include_router(router_message)
main_router.include_router(telegram_webapp_router)
main_router.include_router(router_user)
main_router.include_router(bot_auth_router)


@main_router.get('/', include_in_schema=False)
async def root_redirect(request: Request) -> RedirectResponse:
    """Редирект с корня на страницу входа в админку."""
    return RedirectResponse(
        request.url_for('admin:list', identity='user'),
        status_code=status.HTTP_303_SEE_OTHER,
    )
