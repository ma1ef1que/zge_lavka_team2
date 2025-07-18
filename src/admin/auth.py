from typing import Any

from fastapi import Request
from passlib.hash import bcrypt
from sqladmin import Admin
from sqladmin.authentication import AuthenticationBackend
from sqlalchemy.future import select

from src.core.config import get_async_session
from src.models.user import User, UserRole


class CustomAdmin(Admin):
    """Кастомный админ для редиректов."""

    def get_save_redirect_url(
        self,
        request: Request,
        obj: Any = None,
        form: Any = None,
        **kwargs: Any,
    ) -> str:
        """Возвращает URL для редиректа после сохранения объекта."""
        identity = getattr(self, 'identity', None) or kwargs.get('identity')
        if not identity:
            identity = 'user'
        return request.url_for('admin:list', identity=identity)


class CustomAuth(AuthenticationBackend):
    """Кастомная аутентификация для SQLAdmin."""

    async def login(self, request: Request) -> bool:
        """Проверяет логин и пароль, устанавливает сессию."""
        form = await request.form()
        username: str = form.get('username')
        password: str = form.get('password')
        async for session in get_async_session():
            result = await session.execute(
                select(User).where(User.username == username),
            )
            user = result.scalar_one_or_none()
            if (
                user
                and user.is_active
                and bcrypt.verify(password, user.password)
                and user.role in [UserRole.ADMIN, UserRole.MANAGER]
            ):
                request.session.update(
                    {
                        'token': str(user.id),
                        'role': user.role,
                    },
                )
                return True
        return False

    async def logout(self, request: Request) -> bool:
        """Очищает сессию пользователя."""
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        """Проверяет, авторизован ли пользователь."""
        return 'token' in request.session
