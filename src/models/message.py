from typing import TYPE_CHECKING, Optional

from markupsafe import Markup
from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base import AuditMixin, Base

if TYPE_CHECKING:
    from .image import Image

IMAGE_PREVIEW_TEMPLATE = (
    '<a href="/uploads/{filename}" target="_blank">'
    '<img src="/uploads/{filename}" style="max-height: 200px; margin: 5px;">'
    '</a>'
)


class Message(Base, AuditMixin):
    """Модель системного сообщения."""

    title: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        comment='Заголовок сообщения',
    )
    parent_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey('message.id', name='fk_message_parent'),
        nullable=True,
        comment='ID родителя',
    )
    text: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment='Содержимое сообщения',
    )
    images: Mapped[list['Image']] = relationship(
        back_populates='message',
        cascade='all, delete-orphan',
    )

    @property
    def images_preview(self) -> str:
        """HTML-превью изображений для отображения в админке."""
        if not self.images:
            return ''
        return Markup(
            ' '.join(
                IMAGE_PREVIEW_TEMPLATE.format(filename=img.filename)
                for img in self.images
                if getattr(img, 'filename', None)
            ),
        )
