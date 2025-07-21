from typing import Awaitable, Callable

from fastapi import FastAPI, Request
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.sessions import SessionMiddleware

from src.admin.config import setup_admin
from src.api.routes import main_router
from src.core.config import settings
from src.core.lifespan import lifespan
from src.core.openapi import custom_openapi


class ProxyHeadersMiddleware(BaseHTTPMiddleware):
    """Обновляет схему запроса из заголовка `x-forwarded-proto`."""

    async def dispatch(
            self,
            request: Request,
            call_next: Callable[[Request],
            Awaitable[Response]],
    ) -> Response:
        """Обновляет схему при необходимости."""
        x_forwarded_proto = request.headers.get('x-forwarded-proto')
        if x_forwarded_proto:
            request.scope['scheme'] = x_forwarded_proto
        return await call_next(request)


app = FastAPI(lifespan=lifespan)
app.openapi = lambda: custom_openapi(app)

app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY, path='/')
app.add_middleware(ProxyHeadersMiddleware)
app.mount('/uploads', StaticFiles(directory=settings.UPLOADS), name='uploads')
app.mount(
    '/admin/statics', StaticFiles(directory='src/static/sqladmin'),
    name='admin:statics',
)
app.include_router(main_router)

admin = setup_admin(app)
