from fastapi import Request
from fastapi.responses import RedirectResponse
from passlib.hash import bcrypt
from sqladmin.authentication import AuthenticationBackend
from sqlalchemy.future import select

from src.core.config import get_async_session
from src.models.user import User, UserRole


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
                and bcrypt.verify(password, user.password)
                and user.role in [UserRole.ADMIN, UserRole.MANAGER]
            ):
                request.session.update({'token': str(user.id)})
                return True
        return False

    async def logout(self, request: Request) -> RedirectResponse:
        """Очищает сессию пользователя."""
        request.session.clear()
        response = RedirectResponse(url='/admin/login')
        response.delete_cookie('session', path='/')
        return response

    async def authenticate(self, request: Request) -> bool:
        """Проверяет, авторизован ли пользователь."""
        return 'token' in request.session
