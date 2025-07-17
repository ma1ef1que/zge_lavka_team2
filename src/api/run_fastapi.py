from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from src.admin.config import setup_admin
from src.api.routes import main_router
from src.core.config import settings
from src.core.lifespan import lifespan
from src.core.openapi import custom_openapi

app = FastAPI(lifespan=lifespan)
app.openapi = lambda: custom_openapi(app)

app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY, path='/')

app.mount('/uploads', StaticFiles(directory=settings.UPLOADS), name='uploads')
app.include_router(main_router)

admin = setup_admin(app)
