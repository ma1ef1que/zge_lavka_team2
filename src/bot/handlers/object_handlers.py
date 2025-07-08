from typing import Any, Dict

from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from src.bot.handlers.common import get_main_keyboard, get_navigation_keyboard
from src.bot.handlers.services import get_all_objs_api, get_one_obj_api

router = Router()

OBJECTS_DB: Dict[int, Dict[str, Any]] = {
    1: {"id": 1, "name": "Объект 1", "description": "Описание 1"},
    2: {"id": 2, "name": "Объект 2", "description": "Описание 2"},
    3: {"id": 3, "name": "Объект 3", "description": "Описание 3"},
}


class ObjectStates(StatesGroup):
    """Состояния для FSM, управляющие отображением объектов."""

    all_objects_shown = State()
    waiting_for_object_id = State()
    object_displayed = State()


@router.message(Command("start"))
async def cmd_start(message: types.Message) -> None:
    """Обрабатывает команду /start и отправляет приветственное сообщение."""
    await message.answer(
        "Привет! Выберите действие:",
        reply_markup=get_main_keyboard(show_get_all=True, show_get_one=False),
    )


async def show_main_menu(message: types.Message, state: FSMContext) -> None:
    """Показывает главное меню."""
    await state.clear()
    await message.answer(
        "Главное меню. Выберите опцию:",
        reply_markup=get_main_keyboard(show_get_all=True, show_get_one=False),
    )


@router.message(F.text == "Получить все объекты")
async def get_all_objects(message: types.Message, state: FSMContext) -> None:
    """Возвращает список всех объектов и просит выбрать ID."""
    response = await get_all_objs_api()
    await message.answer(response)

    await state.set_state(ObjectStates.waiting_for_object_id)
    await state.update_data(previous_state="all_objects_shown")

    await message.answer(
        "Введите ID объекта, который хотите посмотреть:",
        reply_markup=get_navigation_keyboard(show_back=True, show_home=True),
    )


@router.message(F.text == "Получить один объект")
async def get_one_object(message: types.Message, state: FSMContext) -> None:
    """Обрабатывает запрос на получение одного объекта по ID."""
    await state.set_state(ObjectStates.waiting_for_object_id)
    await state.update_data(previous_state="main_menu")

    await message.answer(
        "Введите ID объекта:",
        reply_markup=get_navigation_keyboard(show_back=True, show_home=True),
    )


@router.message(
    ObjectStates.waiting_for_object_id,
    lambda message: message.text.isdigit(),
)
async def process_object_id(message: types.Message, state: FSMContext) -> None:
    """Обрабатывает введенный ID объекта."""
    obj_id = int(message.text)
    await state.set_state(ObjectStates.object_displayed)
    await state.update_data(previous_state="waiting_for_object_id")
    response = await get_one_obj_api(obj_id)
    await message.answer(
        response,
        reply_markup=get_navigation_keyboard(show_back=True, show_home=True),
    )


@router.message(ObjectStates.waiting_for_object_id, F.text)
async def invalid_object_id(message: types.Message, state: FSMContext) -> None:
    """Обрабатывает некорректный ввод ID объекта."""
    await message.answer(
        "Пожалуйста, введите корректный числовой ID объекта:",
        reply_markup=get_navigation_keyboard(show_back=True, show_home=True),
    )


@router.message(F.text == "В начало")
async def to_start_handler(message: types.Message, state: FSMContext) -> None:
    """Обрабатывает кнопку 'В начало' — всегда возвращает в главное меню."""
    await state.clear()
    await message.answer(
        "Главное меню. Выберите опцию:",
        reply_markup=get_main_keyboard(
            show_get_all=True,
            show_get_one=False,
        ),
    )


@router.message(F.text == "Назад")
async def back_handler(message: types.Message, state: FSMContext) -> None:
    """Обрабатывает кнопку 'Назад' - возвращает на предыдущий экран."""
    current_state = await state.get_state()
    data = await state.get_data()
    previous_state = data.get("previous_state")

    if current_state == ObjectStates.object_displayed:
        await state.set_state(ObjectStates.waiting_for_object_id)
        await message.answer(
            "Введите ID объекта:",
            reply_markup=get_navigation_keyboard(
                show_back=True,
                show_home=True,
            ),
        )

    elif current_state == ObjectStates.waiting_for_object_id:
        if previous_state == "all_objects_shown":
            await get_all_objects(message, state)
        else:
            await show_main_menu(message, state)

    else:
        await show_main_menu(message, state)
