
from redis.asyncio import Redis

from app.core.password import PwdlibPasswordHash
from app.core.redis import redis_client



def get_password_hasher() -> PwdlibPasswordHash:
    return PwdlibPasswordHash()


def get_redis_client() -> Redis:
    return redis_client