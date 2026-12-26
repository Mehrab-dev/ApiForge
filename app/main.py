
from fastapi import FastAPI

from contextlib import asynccontextmanager

from app.shared.exceptions.exceptions import AppException
from app.shared.exceptions.exception_handlers import app_exception_handler, unhandled_exception_handler
from app.core.logging import setup_logging
from app.core.redis import redis_client, close_redis_connection


setup_logging()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_client.ping()

    yield

    await close_redis_connection()


app = FastAPI(lifespan=lifespan)


app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)


@app.get("/healthy")
async def healthy():
    return {"status": "ok"}