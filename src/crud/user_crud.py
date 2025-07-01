from src.crud.base_crud import BaseCRUD
from src.models.user import User


class UserCRUD(BaseCRUD):
<<<<<<< HEAD
    """User CRUD операции."""

    model = User


"""Пример эндпоинта
@router.post("/user", summary="Добавление пользователя")
async def create_user(session, data: BaseModel - pydantic схема):
    user = await UserCRUD(session).create_user(data)
    return user"""
=======
    model = User





# Пример эндпоинта
# @router.post("/user", summary="Добавление пользователя")
# async def create_user(session, data: BaseModel - pydantic схема):
#     user = await UserCRUD(session).create_user(data)
#     return user
>>>>>>> f9a5bab (Добавление CRUD операций, файл exceptions)
