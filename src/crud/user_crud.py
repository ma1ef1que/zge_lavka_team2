from src.crud.base_crud import BaseCRUD
from src.models.user import User
from src.schemas.user import UserResponse


class UserCRUD(BaseCRUD):
    """User CRUD операции."""

    model = User
    schema = UserResponse


"""Пример эндпоинта
@router.post("/user", summary="Добавление пользователя")
async def create_user(session, data: BaseModel - pydantic схема):
    user = await UserCRUD(session).create_user(data)
    return user"""
