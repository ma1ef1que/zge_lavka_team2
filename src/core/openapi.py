from typing import Any

from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

TITLE = 'Я.HR'
VERSION = '1.0'


def custom_openapi(app: FastAPI) -> dict[str, Any]:
    """Генерирует кастомную OpenAPI схему с OAuth2 аутентификацией."""
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=TITLE,
        version=VERSION,
        routes=app.routes,
    )

    openapi_schema['components']['securitySchemes'] = dict(
        OAuth2PasswordBearer=dict(
            type='oauth2',
            flows=dict(password=dict(tokenUrl='/login')),
        ),
    )

    app.openapi_schema = openapi_schema
    return app.openapi_schema
