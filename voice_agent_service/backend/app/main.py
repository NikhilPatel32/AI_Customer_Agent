from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import app.db.models
from app.api.router import api_router

from app.core.config import settings
from app.core.logger import app_logger
from app.core.middleware import LoggingMiddleware

from app.db.base import Base
from app.db.postgres import engine

from app.core.exceptions import (
    APIException,
    api_exception_handler,
    global_exception_handler,
)


@asynccontextmanager
async def lifespan(app: FastAPI):

    app_logger.info("Starting AI Voice Agent")
    print(Base.metadata.tables.keys())
    Base.metadata.create_all(bind=engine)
    yield

    app_logger.info("Stopping AI Voice Agent")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.add_middleware(LoggingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.add_exception_handler(
    APIException,
    api_exception_handler,
)

app.add_exception_handler(
    Exception,
    global_exception_handler,
)

app.include_router(api_router)

app.mount("/ui", StaticFiles(directory="app/static", html=True), name="ui")
