from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)

from src.bot.config import config
from src.bot.constants import (
    ADMIN_PANEL_TEXT,
    BACK_BUTTON_TEXT,
    HOME_BUTTON_TEXT,
    LAST_MESSAGES_BUTTON_TEXT,
    MORE_BUTTON_TEXT,
    NAVIGATE_CALLBACK,
    NAVIGATE_HOME_CALLBACK,
    START_CHAT_CALLBACK,
    START_CHAT_TEXT,
)

MAX_BUTTONS = 10
MAX_BUTTON_TEXT_LENGTH = 60


def build_message_keyboard(
    messages: list[dict],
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

    start = page * MAX_BUTTONS
    end = start + MAX_BUTTONS
    current_messages = messages[start:end]

    buttons = [
        [
            InlineKeyboardButton(
                text=truncate(msg['title'], MAX_BUTTON_TEXT_LENGTH),
                callback_data=NAVIGATE_CALLBACK.format(id=msg['id'], page=0),
            ),
        ]
        for msg in current_messages
    ]

    first_row_buttons = []
    second_row_buttons = []

    if parent_id:
        first_row_buttons.append(
            InlineKeyboardButton(
                text=BACK_BUTTON_TEXT,
                callback_data=NAVIGATE_CALLBACK.format(id=parent_id, page=0),
            ),
        )
    if page > 0:
        first_row_buttons.append(
            InlineKeyboardButton(
                text=LAST_MESSAGES_BUTTON_TEXT,
                callback_data=NAVIGATE_CALLBACK.format(
                    id=current_id,
                    page=page - 1,
                ),
            ),
        )
    if (page + 1) * MAX_BUTTONS < total:
        first_row_buttons.append(
            InlineKeyboardButton(
                text=MORE_BUTTON_TEXT,
                callback_data=NAVIGATE_CALLBACK.format(
                    id=current_id,
                    page=page + 1,
                ),
            ),
        )
    if show_home:
        second_row_buttons.append(
            InlineKeyboardButton(
                text=HOME_BUTTON_TEXT,
                callback_data=NAVIGATE_HOME_CALLBACK,
            ),
        )
    if first_row_buttons:
        buttons.append(first_row_buttons)
    if second_row_buttons:
        buttons.append(second_row_buttons)
    if user_role in ['admin', 'manager']:
        if config.DOMAIN_NAME[:5] != 'https':
            buttons.append([
                InlineKeyboardButton(
                    text=ADMIN_PANEL_TEXT,
                    callback_data=config.DOMAIN_NAME,
                ),
            ])
        else:
            buttons.append([
                InlineKeyboardButton(
                    text=ADMIN_PANEL_TEXT,
                    web_app=WebAppInfo(url=config.DOMAIN_NAME),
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
