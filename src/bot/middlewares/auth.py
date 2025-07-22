import json
from datetime import timedelta
from typing import Any, Awaitable, Callable, Optional

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message
from redis.asyncio import Redis

from src.bot.api.user import get_user_by_telegram_id
from src.bot.config import config
from src.bot.middlewares.logging import logger

URL_GET_USER = config.DOMAIN_NAME + '/users/by-telegram/{}'

REQUEST_TIMEOUT = 5.0
USER_CACHE_TTL = timedelta(minutes=1)

ACCESS_DENIED = (
    '❌ Вы не зарегистрированы в системе, обратитесь к своему HR менеджеру'
)
AUTH_ERROR = '🔧 На сервере проводятся технические работы, попробуйте позже.'

AUTH_START = 'Начало аутентификации пользователя: user_id={}'
AUTH_SUCCESS = 'Успешная аутентификация пользователя: user_id={}'
AUTH_FAILED = 'Ошибка аутентификации пользователя: user_id={}, ошибка: {}'
USER_NOT_FOUND = 'Пользователь не найден в системе: user_id={}'

CACHE_HIT = 'Пользователь найден в кеше: user_id={}'
CACHE_MISS = 'Пользователь не найден в кеше: user_id={}'
CACHE_READ_ERROR = 'Ошибка чтения из кеша: user_id={}, ошибка: {}'
CACHE_WRITE_ERROR = 'Ошибка записи в кеш: user_id={}, ошибка: {}'

API_REQUEST_START = 'Запрос к API для пользователя: user_id={}'
API_REQUEST_ERROR = 'Ошибка запроса к API: user_id={}, ошибка: {}'


class AuthMiddleware(BaseMiddleware):
    """Middleware для аутентификации пользователей.

    Через внешний API с кешированием в Redis.
    Проверяет наличие пользователя в системе и добавляет данные пользователя в
    контекст обработчиков.
    """

    def __init__(self, redis: Redis) -> None:
        """Инициализирует middleware."""
        self.redis = redis
        self.timeout = REQUEST_TIMEOUT
        self.cache_ttl = USER_CACHE_TTL

    async def __call__(
        self,
        handler: Callable[
            [Message | CallbackQuery, dict[str, Any]],
            Awaitable[Any],
        ],
        event: Message | CallbackQuery,
        data: dict[str, Any],
    ) -> Any:
        """Обрабатывает входящее событие (сообщение или callback)."""
        user_id = event.from_user.id
        logger.info(AUTH_START.format(user_id))
        try:
            cached_user = await self._get_cached_user(user_id)
            if cached_user:
                logger.debug(CACHE_HIT.format(user_id))
                data['user'] = cached_user
                return await handler(event, data)
            logger.debug(CACHE_MISS.format(user_id))
            logger.debug(API_REQUEST_START.format(user_id))
            user = await get_user_by_telegram_id(user_id, self.timeout)
            if user:
                await self._cache_user(user_id, user)
                data['user'] = user
                logger.info(AUTH_SUCCESS.format(user_id))
                return await handler(event, data)
            logger.warning(USER_NOT_FOUND.format(user_id))
            await self._send_response(event, ACCESS_DENIED)
            return None
        except Exception as e:
            logger.error(AUTH_FAILED.format(user_id, str(e)))
            await self._send_response(event, AUTH_ERROR)

    async def _get_cached_user(self, user_id: int) -> Optional[dict]:
        """Получаем пользователя из кеша Redis."""
        try:
            cached = await self.redis.get(f'user:{user_id}')
            return json.loads(cached) if cached else None
        except Exception as e:
            logger.error(CACHE_READ_ERROR.format(user_id, str(e)))
            return None

    async def _cache_user(self, user_id: int, user_data: dict) -> None:
        """Сохраняем пользователя в кеш Redis."""
        try:
            await self.redis.setex(
                f'user:{user_id}',
                self.cache_ttl,
                json.dumps(user_data),
            )
        except Exception as e:
            logger.error(CACHE_WRITE_ERROR.format(user_id, str(e)))

    async def _send_response(
        self,
        event: Message | CallbackQuery,
        message: str,
    ) -> None:
        """Отправляем сообщение пользователю."""
        if isinstance(event, CallbackQuery):
            await event.answer(message, show_alert=True)
        else:
            await event.answer(message)
