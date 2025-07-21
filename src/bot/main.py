import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
from redis.asyncio import Redis

from src.bot.config import config
from src.bot.handlers import navigation
from src.bot.middlewares.auth import AuthMiddleware
from src.bot.middlewares.logging import LoggingMiddleware, logger


async def main() -> None:
    """Функция инициализации и запуска Телеграмм-бота."""
    redis = Redis(
        # host='127.0.0.1',
        host='redis',
        port=6379,
        db=0,
    )

    storage = RedisStorage(redis=redis)

    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher(storage=storage)

    dp.update.outer_middleware(LoggingMiddleware())
    auth_middleware = AuthMiddleware(redis=redis)
    dp.message.middleware(auth_middleware)
    dp.callback_query.middleware(auth_middleware)

    dp.include_router(navigation.router)

    try:
        logger.info('Запуск Telegram-бота...')
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f'Ошибка при работе бота: {e}')
    finally:
        logger.info('Остановка Telegram-бота...')
        await bot.session.close()
        logger.info('Бот остановлен')


if __name__ == '__main__':
    asyncio.run(main())
