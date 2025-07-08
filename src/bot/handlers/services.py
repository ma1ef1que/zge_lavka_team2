import aiohttp
from aiogram.exceptions import TelegramBadRequest

from src.bot.middlewares.logging import logger


async def get_all_objs_api() -> None:
    """Возвращает список всех объектов через API запрос."""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                'http://127.0.0.1:8000/messages/',
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    if data.get('status') != 'Ok' or not data.get('messages'):
                        return "🔍 Нет доступных объектов"
                    objects = data['messages']
                    response_text = await format_objects(objects)
                    try:
                        return response_text
                    except TelegramBadRequest:
                        chunk_size = 10
                        for i in range(0, len(objects), chunk_size):
                            chunk_text = """
                            📋 Список тем (часть {}):\n\n
                            """.format(i//chunk_size + 1)
                            for obj in objects[i:i+chunk_size]:
                                if obj.get('is_active', True):
                                    chunk_text += f"""
                                    🆔: {obj.get('id', 'N/A')},
                                    📚 Тема: {obj.get('topic', 'Без темы')}\n\n
                                    """
                            return chunk_text
                else:
                    logger.error(
                        f"API Error: Status {response.status}, "
                        f"Response: {await response.text()}, ",
                    )
                    return "⚠️ Проходят технические работы, попробуйте позже"
    except aiohttp.ClientError as e:
        logger.error(f"Connection error: {str(e)}", exc_info=True)
        return "⚠️ Проходят технические работы, попробуйте позже"
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return "⚠️ Произошла непредвиденная ошибка, попробуйте позже"


async def format_objects(objects: dict) -> str:
    """Форматирует список объектов в строку."""
    response_text = "📋 Список доступных тем:\n\n"

    for obj in objects:
        if obj.get('is_active', True):
            response_text += (
            f"🆔: {obj.get('id', 'N/A')}, "
            f"📚 Тема: {obj.get('topic', 'Без темы')}\n\n"
            )
    return response_text


async def get_one_obj_api(obj_id: int) -> None:
    """Возвращает запрашиваемый объект через API запрос."""
    try:
        async with aiohttp.ClientSession() as session:
            async with (session.get(f'http://127.0.0.1:8000/messages/{obj_id}')
                        as response):
                if response.status == 200:
                    return await get_message_data(response, obj_id)
                if response.status == 404:
                    return (
                        f"⚠️ Сообщение с ID {obj_id} не найдено"
                    )
                logger.error(
                    f"API error: Status {response.status} "
                    f"for object {obj_id}",
                    exc_info=True,
                )
                return (
                    "🔧 На сервере проводятся технические работы, "
                    "попробуйте позже. "
                )
    except aiohttp.ClientError as e:
        logger.error(
            f"Connection error for object {obj_id}: {str(e)}",
            exc_info=True,
        )
        return (
            "🔧 Проблемы с соединением к серверу, попробуйте позже"
        )
    except Exception as e:
        logger.error(
            f"Unexpected error for object {obj_id}: {str(e)}",
            exc_info=True,
        )
        return (
            "🔧 Произошла непредвиденная ошибка, попробуйте позже"
        )


async def get_message_data(response: dict, obj_id: int) -> None:
    """Обрабатывает ответ запроса и возвращает JSON massage."""
    response_data = await response.json()
    if response_data.get('status') == 'Ok' and 'messages' in response_data:
        message_data = response_data['messages']
        return (
            f"📌 Заголовок: {message_data.get('title', 'Не указано')}\n"
            f"📚 Тема: {message_data.get('topic', 'Не указано')}\n"
            f"✉️ Сообщение:\n{message_data.get('text', 'Не указано')}\n"
        )
    logger.error(
        "Invalid API response structure ,"
        f"for object {obj_id}: {response_data} ,",
        xc_info=True,
    )
    return (
        "🔧 Получен некорректный ответ от сервера, "
        "попробуйте позже."
    )
