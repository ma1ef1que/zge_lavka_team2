from aiogram import types
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def get_main_keyboard(
        show_get_all: bool = True,
        show_get_one: bool = False,
        ) -> ReplyKeyboardMarkup:
    """Возвращает клавиатуру с доступными действиями."""
    builder = ReplyKeyboardBuilder()
    if show_get_all:
        builder.add(types.KeyboardButton(text="Получить все объекты"))
    if show_get_one:
        builder.add(types.KeyboardButton(text="Получить один объект"))
    builder.adjust(1)  # Теперь кнопки будут в одной колонке
    return builder.as_markup(resize_keyboard=True)


def get_navigation_keyboard(
        show_back: bool = True,
        show_home: bool = True,
        ) -> ReplyKeyboardMarkup:
    """Клавиатура с кнопками навигации."""
    builder = ReplyKeyboardBuilder()
    if show_back:
        builder.add(KeyboardButton(text="Назад"))
    if show_home:
        builder.add(KeyboardButton(text="В начало"))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)
