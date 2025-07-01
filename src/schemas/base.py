from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BaseSchemaConfig:
    """Общая конфигурация для всех схем."""

    model_config = ConfigDict(from_attributes=True)


class BaseDBSchema(BaseModel):
    """Общие поля для всех моделей БД."""

    id: int = Field(..., description='ID записи')
    is_active: bool = Field(default=True, description='Активна ли запись')
    created_at: datetime = Field(..., description='Дата создания')
    updated_at: datetime = Field(..., description='Дата обновления')


class BaseCreateUpdateSchema(BaseModel):
    """Общие настройки для схем создания/обновления."""

    model_config = ConfigDict(extra='forbid')
