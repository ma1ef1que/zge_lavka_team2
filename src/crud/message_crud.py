from src.crud.base_crud import BaseCRUD
from src.models.message import Message
from src.schemas.message import MessageResponse


class MessageCRUD(BaseCRUD):
    """Message CRUD."""

    model = Message
    schema = MessageResponse
