import asyncio

from aiogram import Bot, Dispatcher

from src.core.config import settings


async def run_bot() -> None:
    """Запуск телеграмм-бота."""
    bot = Bot(token=settings.BOT_TOKEN)
    dp = Dispatcher()

    # Здесь регистрация роутеров, middleware и т.д.

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == '__main__':
    asyncio.run(run_bot())
