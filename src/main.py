import asyncio
import threading

from src.api.run_fastapi import run_fastapi
from src.bot.run_bot import run_bot


async def run_services() -> None:
    """Одновременный запуск двух приложений."""
    # Запускаем бота в отдельной asyncio-таске
    bot_task = asyncio.create_task(run_bot())

    # FastAPI запускаем в отдельном потоке
    api_thread = threading.Thread(target=run_fastapi, daemon=True)
    api_thread.start()

    try:
        await bot_task
    except asyncio.CancelledError:
        pass
    finally:
        # Корректное завершение
        api_thread.join()


if __name__ == '__main__':
    asyncio.run(run_services())
