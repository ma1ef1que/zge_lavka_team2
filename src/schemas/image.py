from typing import Any, Optional

from pydantic import BaseModel, field_serializer

from src.core.config import settings


class ImageRead(BaseModel):
    """Схема для чтения данных изображения."""

    id: int
    filename: str
    url: Optional[str] = None

    model_config = {
        'from_attributes': True,
    }

    @field_serializer('url', when_used='always')
    def serialize_url(self,  _: Any) -> str:
        """Полный URL для изображения на основе имени файла."""
        return settings.URL_UPLOADS + self.filename
