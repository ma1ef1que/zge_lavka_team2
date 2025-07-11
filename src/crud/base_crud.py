from typing import Any, TypeVar

from pydantic import BaseModel
from sqlalchemy import delete, insert, select, update
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from src.exceptions import ObjectNotFoundException

S = TypeVar("S", bound=BaseModel)


class BaseCRUD:
    """Базовый класс CRUD операций."""

    model = None
    schema = None

    def __init__(self, session: AsyncSession) -> None:
        """__init___."""
        self.session = session

    async def get_all(self) -> list | str:
        """Получение одного объекта."""
        query = select(self.model)
        result = await self.session.execute(query)
        data = result.scalars().all()
        if data:
            return [self.schema.model_validate(
                model, from_attributes=True) for model in data]
        return "There is no object in this models"

    async def get_one(self, **filter_by: Any) -> S:
        """Получение объекта."""
        query = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(query)
        try:
            model = result.scalar_one()
            return self.schema.model_validate(model, from_attributes=True)
        except NoResultFound:
            raise ObjectNotFoundException

    async def create(self, data: BaseModel) -> S:
        """Создание объекта в БД, возвращает созданный объект."""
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

    async def edit(
            self,
            data: BaseModel,
            exclude_unset: bool = False,
            **filter_by: Any) -> S:
        """Редактирование объекта и возвращение обновленного объекта."""
        stmt = (
            update(self.model)
            .filter_by(**filter_by)
            .values(**data.model_dump(exclude_unset=exclude_unset))
        )
        await self.session.execute(stmt)
        stmt_select = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(stmt_select)
        updated_model = result.scalar_one()
        return self.schema.model_validate(updated_model, from_attributes=True)
