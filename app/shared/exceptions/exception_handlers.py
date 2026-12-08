
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

import logging
from typing import cast

from app.shared.exceptions.exceptions import AppException


logger = logging.getLogger(__name__)



async def app_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    exc = cast(AppException, exc)

    return JSONResponse(
        status_code= exc.status_code,
        content= {
            "message": exc.message,
            "status_code": exc.status_code
        }
    )



async def http_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    exc = cast(HTTPException, exc)

    return JSONResponse(
        status_code=exc.status_code,
        content= {
            "message": exc.detail,
            "status_code": exc.status_code
        },
        headers=exc.headers
    )



async def unhandled_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    logger.exception(
        "Unhandled exception handler",
        exc_info=exc
    )

    return JSONResponse(
        status_code=500,
        content= {
            "message": "An unexpected internal server error occurred.",
            "status_code": 500
        }
    )