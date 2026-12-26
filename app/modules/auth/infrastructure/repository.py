
from redis.asyncio import Redis
from redis.exceptions import RedisError
from uuid import UUID

from app.modules.auth.domain.interface_repositories import RedisRepository
from app.shared.exceptions.exceptions import (
    InternalServerException
)



class ImplementRedisRepository(RedisRepository):
    def __init__(self, client: Redis):
        self.client = client


    async def create(
        self,
        *,
        refresh_token: str,
        user_id: UUID,
        ttl: int = 3600*24*7
    ) -> None:
        try:
            await self.client.set(
                name=f"refresh:{refresh_token}",
                value=str(user_id),
                ex=ttl
            )

        except RedisError as exc:
            raise InternalServerException(
                message="Failed to store refresh token"
            ) from exc



    async def get_userid(
        self,
        *,
        refresh_token: str
    ) -> UUID | None:
        try:
            user_id = await self.client.get(name=f"refresh:{refresh_token}")

            if user_id is  None:
                return None

            if isinstance(user_id, bytes):
                user_id = user_id.decode("utf-8")

                return UUID(user_id)

        except RedisError as exc:
            raise InternalServerException(
                message="Failed to retrieve refresh token."
            ) from exc

        except ValueError as exc:
            raise InternalServerException(
                message="Invalid user id stored in Redis."
            ) from exc



    async def delete(
        self,
        *,
        refresh_token: str
    ) -> None:
        try:
            await self.client.delete(f"refresh:{refresh_token}")

        except RedisError as exc:
            raise InternalServerException(
                message="Failed to delete refresh token."
            ) from exc