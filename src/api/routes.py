from fastapi import APIRouter

from src.api.endpoints.message import router as router_message

main_router = APIRouter()
main_router.include_router(router_message)
