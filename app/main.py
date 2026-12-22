
from fastapi import FastAPI

from app.shared.exceptions.exceptions import AppException
from app.shared.exceptions.exception_handlers import app_exception_handler, unhandled_exception_handler
from app.core.logging import setup_logging


setup_logging()

app = FastAPI()


app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)


@app.get("/healthy")
async def healthy():
    return {"status": "ok"}