
import jwt
from jwt.exceptions import ExpiredSignatureError, DecodeError
import time
from uuid import UUID
import secrets

from app.core.config import settings
from app.shared.exceptions.exceptions import (
    UnauthorizedException
)



def generate_access_token(user_id: UUID, expired_in: int = 120) -> str:
    now = time.time()
    payload = {
        "type": "access",
        "user_id": str(user_id),
        "iat": now,
        "exp": now + expired_in
    }

    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.ALGORITHM)



def generate_refresh_token() -> str:
    return secrets.token_urlsafe(64)



def verify_access_token(token: str) -> UUID:
    try:
        decoded = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.ALGORITHM])

        user_id = decoded.get("user_id")
        if not user_id:
            raise UnauthorizedException(
                message="Authentication failed. user id not in the payload."
            )

        if decoded.get("type") != "access":
            raise UnauthorizedException(
                message="Authentication failed. token type invalid."
            )

        return UUID(user_id)

    except ExpiredSignatureError:
        raise UnauthorizedException(
            message="Authentication failed. access token has expired."
        )

    except (DecodeError, ValueError, TypeError):
        raise UnauthorizedException(
            message="Authentication failed. invalid access token."
        )
        