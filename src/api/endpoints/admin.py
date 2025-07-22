import os
import uuid
from typing import Any

import aiofiles
from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    Query,
    Request,
    UploadFile,
    status,
)
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.admin.forms import MessageForm
from src.admin.utils import render_admin_form
from src.api.validators import validate_images, validate_unique_message_title
from src.core.config import get_async_session
from src.exceptions import MessageNotFoundHTTPException
from src.models import Image, Message

MAX_IMAGES_ERROR = 'Можно загрузить не более 10 изображений.'
MAX_IMAGES_EDIT_ERROR = (
    'Можно загрузить не более 10 изображений. '
    'Сейчас уже прикреплено: {current_images_count}.'
)
MAX_NUMBER = 10
ADMIN_MESSAGE_LIST_URL = '/admin/message/list'

router = APIRouter(prefix='/admin', tags=['Admin'])

# --- MESSAGES ---


@router.get(
    '/message/create',
    include_in_schema=False,
    name='admin_message_new_form',
)
async def admin_create_message_get(
    request: Request,
    session: AsyncSession = Depends(get_async_session),
) -> Any:
    """Возвращает форму создания нового сообщения в админке."""
    from src.api.run_fastapi import admin

    result = await session.execute(
        select(Message).where(Message.is_active.is_(True)),
    )
    parents = result.scalars().all()
    return await admin.templates.TemplateResponse(
        request,
        'sqladmin/message_new.html',
        {
            'form': MessageForm(),
            'parent_messages': parents,
            'message': None,
            'error': None,
        },
    )


@router.post('/message/new', include_in_schema=False)
async def message_new(
    request: Request,
    title: str = Form(...),
    text: str = Form(...),
    parent_id: int = Form(None),
    images: list[UploadFile] = File([]),
    session: AsyncSession = Depends(get_async_session),
) -> Any:
    """Обрабатывает создание нового сообщения в админке."""
    from src.api.run_fastapi import admin

    try:
        await validate_unique_message_title(session, title=title)
    except HTTPException as exc:
        result = await session.execute(
            select(Message).where(
                Message.is_active.is_(True),
            ),
        )
        parent_messages = result.scalars().all()
        form = MessageForm(
            title=title,
            text=text,
            parent_id=parent_id,
            images=images,
        )
        return await admin.templates.TemplateResponse(
            request,
            'sqladmin/message_new.html',
            {
                'form': form,
                'parent_messages': parent_messages,
                'message': None,
                'error': exc.detail,
            },
        )
    try:
        await validate_images(images)
    except HTTPException as exc:
        result = await session.execute(
            select(Message).where(
                Message.is_active.is_(True),
            ),
        )
        parent_messages = result.scalars().all()
        form = MessageForm(
            title=title,
            text=text,
            parent_id=parent_id,
            images=images,
        )
        form.images.errors = [exc.detail]
        from src.api.run_fastapi import admin

        return await admin.templates.TemplateResponse(
            request,
            'sqladmin/message_new.html',
            {
                'form': form,
                'parent_messages': parent_messages,
                'message': None,
                'error': exc.detail,
            },
        )
    message = Message(title=title, text=text)
    if images and len(images) > MAX_NUMBER:
        form = MessageForm(
            title=title,
            text=text,
            parent_id=parent_id,
            images=images,
        )
        form.images.errors = [MAX_IMAGES_ERROR]
        from src.api.run_fastapi import admin

        result = await session.execute(
            select(Message).where(
                Message.is_active.is_(True),
            ),
        )
        parent_messages = result.scalars().all()
        return await admin.templates.TemplateResponse(
            request,
            'sqladmin/message_new.html',
            {
                'request': request,
                'form': form,
                'error': MAX_IMAGES_ERROR,
                'admin': admin,
                'parent_messages': parent_messages,
            },
        )
    if parent_id:
        message.parent_id = parent_id
    session.add(message)
    await session.commit()
    for image in images:
        if not image.filename:
            continue
        filename = f'{uuid.uuid4().hex}{os.path.splitext(image.filename)[1]}'
        file_path = os.path.join('src', 'uploads', filename)
        async with aiofiles.open(file_path, 'wb') as out_file:
            content = await image.read()
            await out_file.write(content)
        img_obj = Image(filename=filename, message_id=message.id)
        session.add(img_obj)
    await session.commit()
    return RedirectResponse(
        ADMIN_MESSAGE_LIST_URL,
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get(
    '/message/edit/{message_id}',
    include_in_schema=False,
    name='admin_message_edit_form',
)
async def message_edit_form(
    request: Request,
    message_id: int,
    session: AsyncSession = Depends(get_async_session),
) -> Any:
    """Возвращает форму редактирования сообщения в админке."""
    from src.api.run_fastapi import admin

    stmt = (
        select(Message)
        .options(selectinload(Message.images))
        .where(Message.id == message_id)
    )
    result = await session.execute(stmt)
    message = result.scalars().first()
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    res = await session.execute(
        select(Message).where(Message.is_active.is_(True)),
    )
    parents = res.scalars().all()

    return await admin.templates.TemplateResponse(
        request,
        'sqladmin/message_edit.html',
        {
            'form': None,
            'parent_messages': parents,
            'message': message,
            'error': None,
        },
    )


@router.post('/message/edit/{message_id}', include_in_schema=False)
async def message_edit(
    request: Request,
    message_id: int,
    title: str = Form(...),
    text: str = Form(...),
    parent_id: int = Form(None),
    images: list[UploadFile] = File([]),
    session: AsyncSession = Depends(get_async_session),
) -> Any:
    """Обрабатывает редактирование сообщения в админке."""
    message: Message | None = await session.get(Message, message_id)
    if not message:
        raise MessageNotFoundHTTPException
    try:
        await validate_unique_message_title(
            session,
            title=title,
            exclude_id=message_id,
        )
    except HTTPException as exc:
        result = await session.execute(
            select(Image).where(Image.message_id == message_id),
        )
        current_images = result.scalars().all()
        current_images_count = len(current_images)
        form = MessageForm(
            title=title,
            text=text,
            parent_id=parent_id,
            images=images,
        )
        form.title.errors = [exc.detail]

        from src.api.run_fastapi import admin

        stmt = (
            select(Message)
            .options(selectinload(Message.images))
            .where(Message.id == message_id)
        )
        result_msg = await session.execute(stmt)
        message = result_msg.scalars().first()
        res = await session.execute(
            select(Message).where(
                Message.is_active.is_(True),
            ),
        )
        parent_messages = res.scalars().all()
        return render_admin_form(
            request,
            form,
            admin,
            'message',
            error=exc.detail,
            template_name='sqladmin/message_edit.html',
            extra_context={
                'message': message,
                'parent_messages': parent_messages,
            },
        )
    try:
        await validate_images(images)
    except HTTPException as exc:
        result = await session.execute(
            select(Image).where(Image.message_id == message_id),
        )
        current_images = result.scalars().all()
        current_images_count = len(current_images)
        form = MessageForm(
            title=title,
            text=text,
            parent_id=parent_id,
            images=images,
        )
        form.images.errors = [exc.detail]
        from src.api.run_fastapi import admin

        stmt = (
            select(Message)
            .options(selectinload(Message.images))
            .where(Message.id == message_id)
        )
        result_msg = await session.execute(stmt)
        message = result_msg.scalars().first()
        res = await session.execute(
            select(Message).where(
                Message.is_active.is_(True),
            ),
        )
        parent_messages = res.scalars().all()
        return render_admin_form(
            request,
            form,
            admin,
            'message',
            error=exc.detail,
            template_name='sqladmin/message_edit.html',
            extra_context={
                'message': message,
                'parent_messages': parent_messages,
            },
        )
    result = await session.execute(
        select(Image).where(Image.message_id == message_id),
    )
    current_images = result.scalars().all()
    current_images_count = len(current_images)
    new_images_count = len([img for img in images if img.filename])
    total_images = current_images_count + new_images_count
    if total_images > MAX_NUMBER:
        form = MessageForm(
            title=title,
            text=text,
            parent_id=parent_id,
            images=images,
        )
        form.images.errors = [
            MAX_IMAGES_EDIT_ERROR.format(
                current_images_count=current_images_count,
            ),
        ]
        from src.api.run_fastapi import admin

        stmt = (
            select(Message)
            .options(selectinload(Message.images))
            .where(Message.id == message_id)
        )
        result_msg = await session.execute(stmt)
        message = result_msg.scalars().first()
        res = await session.execute(
            select(Message).where(
                Message.is_active.is_(True),
            ),
        )
        parent_messages = res.scalars().all()
        return render_admin_form(
            request,
            form,
            admin,
            'message',
            error=MAX_IMAGES_EDIT_ERROR.format(
                current_images_count=current_images_count,
            ),
            template_name='sqladmin/message_edit.html',
            extra_context={
                'message': message,
                'parent_messages': parent_messages,
            },
        )
    message.title = title
    message.text = text
    message.parent_id = parent_id if parent_id else None
    await session.commit()
    for image in images:
        if not image.filename:
            continue
        filename = f'{uuid.uuid4().hex}{os.path.splitext(image.filename)[1]}'
        file_path = os.path.join('src', 'uploads', filename)
        async with aiofiles.open(file_path, 'wb') as out_file:
            content = await image.read()
            await out_file.write(content)
        img_obj = Image(filename=filename, message_id=message.id)
        session.add(img_obj)
    await session.commit()
    return RedirectResponse(
        ADMIN_MESSAGE_LIST_URL,
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get(
    '/message/search',
    include_in_schema=False,
    name='admin_message_search',
)
async def admin_message_search(
    q: str = Query('', alias='term'),
    session: AsyncSession = Depends(get_async_session),
) -> Any:
    """Поиск сообщений для админки по подстроке."""
    stmt = (
        select(Message.id, Message.title)
        .where(Message.is_active.is_(True))
        .order_by(Message.created_at.desc())
        .limit(MAX_NUMBER)
    )
    if q:
        stmt = stmt.where(Message.title.ilike(f'%{q}%'))

    rows = (await session.execute(stmt)).all()
    return [{'id': id_, 'text': title} for id_, title in rows]
