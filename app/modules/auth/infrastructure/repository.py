
from redis.exceptions import RedisError
from redis.asyncio import Redis
from uuid import UUID

from app.modules.auth.domain.interface_repository import RefreshTokenRepository
from app.shared.exceptions.exceptions import InternalServerException



class RedisRefreshTokenRepository(RefreshTokenRepository):
    def __init__(self, redis: Redis):
        self.redis = redis


    async def create(self, *, refresh_token: str, user_id: UUID, ttl: int = 3600*24*7) -> None:
        key = f"refresh:{refresh_token}"
        try:
            await self.redis.set(
                name=key,
                value=str(user_id),
                ex=ttl
            )

        except RedisError as exc:
            raise  InternalServerException(
                message="An unexpected redis error occurred."
            ) from exc



    async def get_user_id(
        self,
        *,
        refresh_token: str
    ) -> UUID | None:
        key = f"refresh:{refresh_token}"
        try:
            user_id = await self.redis.get(key)
            if user_id is None:
                return None

            return UUID(user_id.decode() if isinstance(user_id, bytes) else user_id)

        except RedisError as exc:
            raise InternalServerException(
                message="An unexpected redis error occurred."
            ) from exc



    async def delete(
        self,
        *,
        refresh_token: str
    ) -> None:
        key = f"refresh:{refresh_token}"
        try:
            await self.redis.delete(key)

        except RedisError as exc:
            raise InternalServerException(
                message="An unexpected redis error occurred."
            ) from exc