from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.get("", summary="Получение всех пользователей")
async def get_all_users() -> None:
    """Отдает всех пользователей из БД."""
    ...
