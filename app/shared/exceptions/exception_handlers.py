
from fastapi import Request
from fastapi.responses import JSONResponse

from typing import cast

from app.shared.exceptions.exceptions import AppException



def app_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    exc = cast(AppException, exc)

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.message,
            "status_code": exc.status_code
        }
    )


def unhandled_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={
            "message": "Internal server error",
            "status_code": 500
        }
    )