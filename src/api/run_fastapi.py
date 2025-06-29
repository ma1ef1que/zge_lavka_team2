import uvicorn
from fastapi import FastAPI

from src.core.config import settings

app = FastAPI()

# Здесь регистрация роутеров API


def run_fastapi() -> None:
    """Запуск fastapi-приложения."""
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        log_level='info',
    )


if __name__ == '__main__':
    run_fastapi()
