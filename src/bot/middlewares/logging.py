import logging
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Update

logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )
logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseMiddleware):
    """Middleware для логирования входящих обновлений."""

    async def __call__(
        self,
        handler: Callable[[Update, Dict[str, Any]], Awaitable[Any]],
        event: Update,
        data: Dict[str, Any],
    ) -> Any:
        """Обрабатывает входящие обновления и логирует их.

        :param handler: Обработчик обновления
        :param event: Входящее обновление
        :param data: Дополнительные данные контекста
        """
        user = data.get("event_from_user")
        if user:
            logger.info(f"User {user.id} triggered {handler.__name__}")
        return await handler(event, data)
