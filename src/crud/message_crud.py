from src.crud.base_crud import BaseCRUD
from src.models.message import Message


class MessageCRUD(BaseCRUD):
    """Message CRUD."""

    model = Message
