import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
from redis.asyncio import Redis

from src.bot.config import config
from src.bot.handlers import object_handlers
from src.bot.middlewares.logging import LoggingMiddleware, logger


async def main() -> None:
    """Функция инициализации и запуска Телеграмм-бота."""
    redis = Redis(
        host='127.0.0.1',
        port=6379,
        db=0,
    )

    storage = RedisStorage(redis=redis)

    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher(storage=storage)

    dp.update.outer_middleware(LoggingMiddleware())

    dp.include_router(object_handlers.router)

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
