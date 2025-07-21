from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.types import CallbackQuery
from httpx import HTTPStatusError

from src.bot.api.messages import get_message
from src.bot.handlers.renderers import MessageRenderer

MESSAGE_NOT_FOUND_TEXT = 'Сообщение не найдено.'

router = Router()


@router.message(Command('start'))
async def start_handler(message: types.Message, user: dict) -> None:
    """Обрабатывает команду /start и показывает приветственное сообщение."""
    try:
        msg = await get_message(
            chat_id=message.chat.id,
            bot=message.bot,
            message_id=1,
        )
        renderer = MessageRenderer(bot=message.bot)
        await renderer.render_message(
            chat_id=message.chat.id,
            msg=msg,
            user_role=user.get('role', 'user'),
        )
    except HTTPStatusError:
        await message.bot.send_message(message.chat.id, MESSAGE_NOT_FOUND_TEXT)


@router.callback_query(F.data.startswith('navigate'))
async def navigate_callback(callback: CallbackQuery, user: dict) -> None:
    """Обрабатывает нажатие навигационной кнопки."""
    _, message_id_str, page_str = callback.data.split(':')
    message_id = int(message_id_str)
    page = int(page_str)
    try:
        msg = await get_message(
            chat_id=callback.message.chat.id,
            bot=callback.bot,
            message_id=message_id,
            page=page,
        )
        renderer = MessageRenderer(bot=callback.bot)
        await renderer.render_message(
            chat_id=callback.message.chat.id,
            msg=msg,
            page=page,
            delete_previous=callback.message,
            user_role=user.get('role', 'user'),
        )

    except HTTPStatusError:
        await callback.bot.send_message(
            callback.message.chat.id,
            MESSAGE_NOT_FOUND_TEXT,
        )

    await callback.answer()


@router.callback_query(F.data == 'start_chat')
async def start_chat_callback(callback: CallbackQuery) -> None:
    """Обрабатывает кнопку 'Если не нашел ответ на свой вопрос'."""
    renderer = MessageRenderer(bot=callback.bot)
    await renderer.show_hr_info(callback)
