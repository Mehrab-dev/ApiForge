
import jwt
from jwt.exceptions import DecodeError, ExpiredSignatureError
from uuid import UUID
import time
import secrets

from app.core.config import settings
from app.shared.exceptions.exceptions import UnauthorizedException



def generate_access_token(user_id: UUID, expired_in: int = 120):
    now = time.time()
    payload = {
        "type": "access",
        "user_id": str(user_id),
        "iat": now,
        "exp": now + expired_in
    }

    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)



def generate_refresh_token():
    return secrets.token_urlsafe(64)



def decode_access_token(token: str) -> UUID:
    try:
        decoded = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        
        user_id = decoded.get("user_id")
        if user_id is None:
            raise UnauthorizedException(
                message="authentication failed. user id not in the payload."
            )

        if decoded.get("type") != "access":
            raise UnauthorizedException(
                message="authentication failed. token type invalid."
            )

        return UUID(user_id)

    except ExpiredSignatureError:
        raise UnauthorizedException(
            message="Authentication failed. token expired."
        )
    except (DecodeError, ValueError, TypeError):
        raise UnauthorizedException(
            message="Authentication failed."
        )