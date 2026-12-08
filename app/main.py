
from fastapi import FastAPI, HTTPException

from app.modules.users.presentation.routers import router as user_router
from app.modules.auth.presentation.routers import router as auth_router

from app.shared.exceptions.exceptions import AppException
from app.shared.exceptions.exception_handlers import (
    app_exception_handler,
    http_exception_handler,
    unhandled_exception_handler
)



app = FastAPI()

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)

app.include_router(user_router)
app.include_router(auth_router)