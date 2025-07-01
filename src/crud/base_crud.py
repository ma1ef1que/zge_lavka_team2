from typing import Any, Sequence

from pydantic import BaseModel
from sqlalchemy import Row, RowMapping, delete, insert, select, update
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

    async def get_all(self) -> Sequence[Row | RowMapping | Any]:
        """Получение одного объекта."""
        query = select(self.model)
        result =  await self.session.execute(query)
        return result.scalars().all()

    async def get_one(self, **filter_by: Any) -> User:
        """Получение объекта."""
        query = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(query)
        try:
            model = result.scalar_one()
        except NoResultFound:
            raise ObjectNotFoundException
        return model

    async def create_user(self, data: BaseModel) -> User:
        """Создание пользователя в БД, возвращает созданный объект."""
        stmt = insert(self.model).values(
            **data.model_dump()).returning(self.model)
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.scalars().one()

    async def delete(self, **filter_by: Any) -> None:
        """Удаление объекта из БД."""
        stmt = delete(self.model).filter_by(**filter_by)
        await self.session.execute(stmt)
        await self.session.commit()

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
