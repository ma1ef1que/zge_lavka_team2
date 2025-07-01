"""Основной файл для запуска FastAPI-приложения."""

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from sqladmin import Admin
from starlette.middleware.sessions import SessionMiddleware

from src.admin.auth import CustomAuth
from src.admin.user_admin import MessageAdmin, UserAdmin
from src.api.auth import router as auth_router
from src.api.routes import main_router
from src.core.config import engine, settings

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key='secret-key')

# Подключаем статику
app.mount('/static', StaticFiles(directory='src/web/static'), name='static')

# SQLAdmin с авторизацией
admin = Admin(
    app,
    engine,
    authentication_backend=CustomAuth(secret_key='secret-key'),
)
admin.add_view(UserAdmin)
admin.add_view(MessageAdmin)

# Здесь регистрация роутеров API
app.include_router(auth_router)
app.include_router(main_router)


def run_fastapi() -> None:
    """Запуск FastAPI-приложения и интеграция SQLAdmin."""
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        log_level='info',
    )


if __name__ == '__main__':
    run_fastapi()
