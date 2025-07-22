from aiogram import Bot, types
from aiogram.types import CallbackQuery

from src.bot.config import config
from src.bot.constants import (
    BACK_BUTTON_TEXT,
    HOME_BUTTON_TEXT,
    NAVIGATE_HOME_CALLBACK,
)
from src.bot.handlers.inline_keyboards import build_message_keyboard

UPLOAD_IMAGE_URL = config.DOMAIN_NAME + '/uploads/{filename}'
MAX_IMAGES = 10
HR_TEXT = 'Заполни форму и мы поможем тебе  https://forms.yandex.ru/surveys/13726809.cf72b87f7de3ca3f11c215f9e886e197772e5d21/'


class MessageRenderer:
    """Отвечает за отображение сообщений пользователю в Telegram."""

    def __init__(self, bot: Bot) -> None:
        """Инициализирует рендерер с экземпляром бота."""
        self.bot = bot

    async def _send_photo_by_url(self, chat_id: int, url: str) -> None:
        await self.bot.send_photo(chat_id, photo=url)

    async def render_message(
        self,
        chat_id: int,
        msg: dict,
        page: int = 0,
        delete_previous: types.Message | None = None,
        user_role: str = 'user',
    ) -> None:
        """Отправляет сообщение с текстом и ссылками на изображения."""
        children = msg['children'] or []
        total = len(children)

        image_urls = [
            UPLOAD_IMAGE_URL.format(
                base=config.DOMAIN_NAME,
                filename=img['filename'],
            )
            for img in msg['images']
            if img['filename']
        ][:MAX_IMAGES]

        images = (
            '\n'.join(
                f'<a href="{url}">{url.split("/")[-1]}</a>'
                for url in image_urls
            )
            if image_urls
            else ''
        )

        keyboard = build_message_keyboard(
            messages=children,
            current_id=msg['id'],
            parent_id=msg['parent_id'],
            page=page,
            total=total,
            show_home=msg['id'] != 1 or page > 0,
            user_role=user_role,
        )

        content = (
            f'<b>{msg["title"]}</b>\n\n{msg["text"]}'
            if msg['text']
            else msg['title']
        )
        if images:
            content += f'\n\n{images}'

        if delete_previous:
            await delete_previous.delete()

        await self.bot.send_message(
            chat_id,
            content,
            reply_markup=keyboard,
            parse_mode='HTML',
            disable_web_page_preview=False,
        )

    async def show_hr_info(self, callback: CallbackQuery) -> None:
        """Показывает информацию по HR со ссылками кнопок назад и домой."""
        new_text = HR_TEXT

        keyboard = types.InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    types.InlineKeyboardButton(
                        text=BACK_BUTTON_TEXT,
                        callback_data=NAVIGATE_HOME_CALLBACK,
                    ),
                    types.InlineKeyboardButton(
                        text=HOME_BUTTON_TEXT,
                        callback_data=NAVIGATE_HOME_CALLBACK,
                    ),
                ],
            ],
        )

        if (
            callback.message.text != new_text
            or callback.message.reply_markup != keyboard
        ):
            await callback.message.edit_text(
                new_text,
                reply_markup=keyboard,
            )

        await callback.answer()
