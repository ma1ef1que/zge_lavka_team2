<<<<<<< HEAD
from typing import Any

from pydantic import BaseModel
from sqlalchemy import delete, insert, select, update
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from src.exceptions import ObjectNotFoundException
from src.models.user import User


class BaseCRUD:
    """Базовый класс CRUD операций."""

    model = None

    def __init__(self, session: AsyncSession) -> None:
        """__init___."""
        self.session = session

    async def get_one(self, **filter_by: Any) -> User:
        """Получение объекта."""
=======
from pydantic import BaseModel
from sqlalchemy import insert, delete, select, update
from sqlalchemy.exc import NoResultFound

from src.exceptions import ObjectNotFoundException


class BaseCRUD:
    model = None

    def __init__(self, session):
        self.session = session

    async def get_one(self, **filter_by):
        """Получение объекта"""
>>>>>>> f9a5bab (Добавление CRUD операций, файл exceptions)
        query = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(query)
        try:
            model = result.scalar_one()
        except NoResultFound:
            raise ObjectNotFoundException
        return model

<<<<<<< HEAD
    async def create_user(self, data: BaseModel) -> User:
        """Создание пользователя в БД, возвращает созданный объект."""
        stmt = insert(self.model).values(
            **data.model_dump()).returning(self.model)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.scalars().one()

    async def delete(self, **filter_by: Any) -> None:
        """Удаление объекта из БД."""
=======
    async def create_user(self, data: BaseModel):
        """Создание пользователя в БД, возвращает созданный объект"""

        stmt = insert(self.model).values(**data.model_dump()).returning(self.model)
        result = await self.session.execute(stmt)
        await self.session.commit()
        model = result.scalars().one()
        return model

    async def delete(self, **filter_by):
        """Удаление объекта из БД"""
>>>>>>> f9a5bab (Добавление CRUD операций, файл exceptions)
        stmt = delete(self.model).filter_by(**filter_by)
        await self.session.execute(stmt)
        await self.session.commit()

<<<<<<< HEAD
    async def edit(self, data: BaseModel,
                   exclude_unset: bool = False,
                   **filter_by: Any) -> None:
        """Редактирование объекта."""
        stmt = (
            update(self.model)
            .filter_by(**filter_by)
            .values(**data.model_dump(exclude_unset=exclude_unset))
        )

        await self.session.execute(stmt)

# exclude_unset=True - те поля которые
# не изменялись, не будут записываться
# как null в таблицу, в ручке на PATCH запрос
# нужно обязательно поставить exclude_unset=True
=======

    async def edit(self, data: BaseModel, exclude_unset: bool = False, **filter_by):
        stmt = (
            update(self.model)
            .filter_by(**filter_by)
            .values(**data.model_dump(exclude_unset=exclude_unset))     # exclude_unset=True - те поля которые
        )                                                               # не изменялись, не будут записываться
                                                                        # как null в таблицу, в ручке на PATCH запрос нужно обязательно поставить exclude_unset=True
        await self.session.execute(stmt)


>>>>>>> f9a5bab (Добавление CRUD операций, файл exceptions)
