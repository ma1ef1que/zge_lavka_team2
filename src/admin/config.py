from fastapi import FastAPI

from src.admin.auth import CustomAdmin, CustomAuth
from src.admin.view.image import ImageAdmin
from src.admin.view.message import MessageAdmin
from src.admin.view.user import UserAdmin
from src.core.config import engine, settings


def setup_admin(app: FastAPI) -> CustomAdmin:
    """Настраивает и регистрирует админ-панель с представлениями."""
    admin = CustomAdmin(
        app,
        engine,
        authentication_backend=CustomAuth(secret_key=settings.SECRET_KEY),
        templates_dir=settings.ADMIN_TEMPLATES_DIR,
    )

    admin.add_view(UserAdmin)
    admin.add_view(MessageAdmin)
    admin.add_view(ImageAdmin)

    return admin
