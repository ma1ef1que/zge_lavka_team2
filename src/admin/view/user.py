from typing import Any

from fastapi import HTTPException, Request, status
from passlib.hash import bcrypt
from sqladmin import action
from sqlalchemy import select, update
from starlette.responses import RedirectResponse

from src.admin.forms import UserForm
from src.admin.validators import (
    validate_admin_change,
    validate_admin_delete,
    validate_unique_user,
)
from src.admin.view.base import BaseAdminView
from src.core.config import get_async_session
from src.models.user import User


class UserAdmin(BaseAdminView, model=User):
    """Админ-класс для модели User."""

    name = 'Пользователь'
    name_plural = 'Пользователи'
    identity = 'user'
    can_create = True
    column_labels = {
        'username': 'Имя пользователя',
        'role': 'Роль',
        'telegram_id': 'Telegram ID',
        'is_active': 'Активен',
        'created_at': 'Создан',
        'updated_at': 'Обновлен',
    }
    column_list = [
        User.username,
        User.role,
        User.telegram_id,
        User.is_active,
    ]
    column_details_list = [
        User.username,
        User.role,
        User.telegram_id,
        User.is_active,
        User.created_at,
        User.updated_at,
    ]
    column_default_sort = [
        (User.is_active, True),
        (User.created_at, True),
    ]
    column_searchable_list = [User.username]
    form_columns = [
        User.username,
        User.password,
        User.role,
        User.telegram_id,
    ]
    column_sortable_list = [
        User.username,
        User.role,
        User.telegram_id,
        User.is_active,
    ]
    form = UserForm
    column_filters = [User.id]

    @action(
        name='restore',
        label='Активировать',
        add_in_detail=True,
    )
    async def restore(self, request: Request) -> RedirectResponse:
        """Активирует выбранные объекты."""
        if request.session.get('role') != 'admin':
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
            )
        pks_str = request.query_params.get('pks')
        if pks_str:
            pks = [int(pk) for pk in pks_str.split(',') if pk]
            async with self.session_maker() as session:
                await session.execute(
                    update(self.model)
                    .where(self.model.id.in_(pks))
                    .values(is_active=True),
                )
                await session.commit()

        referer = request.headers.get('referer')
        if referer:
            return RedirectResponse(referer)

        return RedirectResponse(
            request.url_for('admin:list', identity=self.identity),
        )

    def is_action_allowed(self, request: Request, name: str) -> bool:
        """Определяет, разрешено ли действие для пользователя."""
        if name in {'delete', 'create', 'edit', 'restore'}:
            return request.session.get('role') == 'admin'
        return True

    async def on_model_change(
        self,
        data: dict,
        model: User,
        is_created: bool,
        request: Request,
        form: Any = None,
    ) -> None:
        """Обработчик изменения модели пользователя."""
        async for session in get_async_session():
            await validate_unique_user(
                session,
                username=data.get('username'),
                telegram_id=data.get('telegram_id'),
                exclude_id=(
                    getattr(model, 'id', None) if not is_created else None
                ),
            )
            break
        """Хеширует пароль при создании или изменении пользователя."""
        if is_created:
            validate_admin_change(request)
        else:
            validate_admin_change(request)
        if 'password' in data and data['password']:
            data['password'] = bcrypt.hash(data['password'])

    async def on_model_delete(
        self,
        model: User,
        request: Request,
    ) -> None:
        """Удаляет пользователя.

        Доступно только для админа (проверка через валидатор).
        """
        validate_admin_delete(request)

    async def delete_model(self, request: Request, pk: int) -> None:
        """Удаляет пользователя по первичному ключу."""
        pk = int(pk)
        stmt = update(User).where(User.id == pk).values(is_active=False)
        async with self.session_maker() as session:
            await session.execute(stmt)
            await session.commit()

        obj_stmt = select(User).where(User.id == pk)
        async with self.session_maker() as session:
            obj = (await session.execute(obj_stmt)).scalars().first()
        await self.on_model_delete(obj, request)
        await self.after_model_delete(obj, request)

    def is_accessible(self, request: Request) -> bool:
        """Определяет доступность раздела для пользователя.

        Доступ предоставляется админам и менеджерам.
        """
        return request.session.get('role') in ('admin', 'manager')

    def is_visible(self, request: Request) -> bool:
        """Определяет, виден ли раздел для пользователя (админ и менеджер)."""
        return request.session.get('role') in ('admin', 'manager')
