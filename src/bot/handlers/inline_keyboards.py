from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from src.bot.config import config
from src.bot.constants import (
    ADMIN_PANEL_TEXT,
    BACK_BUTTON_TEXT,
    HOME_BUTTON_TEXT,
    MORE_BUTTON_TEXT,
    NAVIGATE_CALLBACK,
    NAVIGATE_HOME_CALLBACK,
    START_CHAT_CALLBACK,
    START_CHAT_TEXT,
)
from src.models.message import Message

MAX_BUTTONS = 10
MAX_BUTTON_TEXT_LENGTH = 60


def build_message_keyboard(
    messages: list[Message],
    current_id: int,
    parent_id: int | None,
    page: int,
    total: int,
    show_home: bool = False,
    user_role: str = 'user',
) -> InlineKeyboardMarkup:
    """Создание клавиатуры с кнопками сообщений и управления навигацией."""

    def truncate(text: str, max_length: int) -> str:
        return (
            text if len(text) <= max_length else text[: max_length - 1] + '…'
        )

    buttons = [
        [
            InlineKeyboardButton(
                text=truncate(msg.title, MAX_BUTTON_TEXT_LENGTH),
                callback_data=NAVIGATE_CALLBACK.format(id=msg.id, page=0),
            ),
        ]
        for msg in messages
    ]

    nav_buttons = []
    if parent_id:
        nav_buttons.append(
            InlineKeyboardButton(
                text=BACK_BUTTON_TEXT,
                callback_data=NAVIGATE_CALLBACK.format(id=parent_id, page=0),
            ),
        )
    if (page + 1) * MAX_BUTTONS < total:
        nav_buttons.append(
            InlineKeyboardButton(
                text=MORE_BUTTON_TEXT,
                callback_data=NAVIGATE_CALLBACK.format(
                    id=current_id,
                    page=page + 1,
                ),
            ),
        )
    if show_home:
        nav_buttons.append(
            InlineKeyboardButton(
                text=HOME_BUTTON_TEXT,
                callback_data=NAVIGATE_HOME_CALLBACK,
            ),
        )
    if nav_buttons:
        buttons.append(nav_buttons)
    if user_role in ['admin', 'manager']:
        # from aiogram.types import WebAppInfo
        buttons.append([
            InlineKeyboardButton(
                text=ADMIN_PANEL_TEXT,
                callback_data=config.BASE_URL,
                # web_app=WebAppInfo(url=config.BASE_URL)
            ),
        ])
    else:
        buttons.append([
            InlineKeyboardButton(
                text=START_CHAT_TEXT,
                callback_data=START_CHAT_CALLBACK,
            ),
        ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)
