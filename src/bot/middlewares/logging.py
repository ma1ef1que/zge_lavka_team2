import functools
import logging
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Update

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
)
logger = logging.getLogger(__name__)


def get_handler_name(handler: Callable) -> str:
    """Получить имя обработчика, включая поддержку functools.partial."""
    if isinstance(handler, functools.partial):
        return get_handler_name(handler.func)
    if hasattr(handler, '__name__'):
        return handler.__name__
    return repr(handler)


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
        user = data.get('event_from_user')
        if user:
            handler_name = get_handler_name(handler)
            logger.info(f'User {user.id} triggered {handler_name}')
        return await handler(event, data)
