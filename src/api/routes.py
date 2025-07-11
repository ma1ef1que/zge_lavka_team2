from fastapi import APIRouter

from src.api.auth import router as auth_router
from src.api.endpoints.message import router as router_message
from src.api.endpoints.users import router as user_router
from src.api.telegram_webapp import router as telegram_webapp_router

main_router = APIRouter()
main_router.include_router(router_message)
main_router.include_router(telegram_webapp_router)
main_router.include_router(auth_router)
main_router.include_router(user_router)
