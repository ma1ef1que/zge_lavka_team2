from typing import Any

from fastapi import Request

from src.core.config import templates


def render_admin_form(
    request: Request,
    form: Any,
    admin: Any,
    model_view_identity: str,
    error: Any = None,
    template_name: str = 'sqladmin/create.html',
    status_code: int = 400,
    extra_context: dict = None,
) -> Any:
    """Рендерит форму для админки с заданными параметрами.

    Args:
        request: Объект запроса.
        form: Форма для рендера.
        admin: Админ-класс.
        model_view_identity: Идентификатор view.
        error: Ошибка (если есть).
        template_name: Имя шаблона.
        status_code: HTTP-статус.
        extra_context: Дополнительные переменные для передачи в шаблон.

    Returns:
        Ответ с отрендеренной формой.

    """
    if isinstance(admin._views, dict):
        model_view = admin._views[model_view_identity]
    else:
        model_view = next(
            v
            for v in admin._views
            if getattr(v, 'identity', None) == model_view_identity
        )
    context = {
        'request': request,
        'form': form,
        'model_view': model_view,
        'admin': admin,
    }
    if error:
        context['error'] = error
    if extra_context:
        context.update(extra_context)
    return templates.TemplateResponse(
        template_name,
        context,
        status_code=status_code,
    )
