
from fastapi import Depends
from redis.asyncio import Redis

from app.modules.auth.application.services import AuthService
from app.shared.interfaces.unit_of_work import UnitOfWork
from app.shared.interfaces.interface_password import PasswordHasher
from app.modules.users.domain.interface_repository import UserRepository
from app.modules.auth.infrastructure.repository import RedisRefreshTokenRepository
from app.modules.auth.domain.interface_repository import RefreshTokenRepository

from app.core.dependencies import get_password_hasher
from app.modules.users.presentation.dependencies import get_user_repository
from app.database.dependencies import get_unit_of_work
from app.core.dependencies import get_redis_client



def get_redis_repository(
    redis: Redis = Depends(get_redis_client)
) -> RedisRefreshTokenRepository:
    return RedisRefreshTokenRepository(redis=redis)



def get_auth_service(
    uow: UnitOfWork = Depends(get_unit_of_work),
    user_repository: UserRepository = Depends(get_user_repository),
    hasher: PasswordHasher = Depends(get_password_hasher),
    redis: RefreshTokenRepository = Depends(get_redis_repository)
) -> AuthService:
    return AuthService(
        uow=uow,
        user_repository=user_repository,
        hasher=hasher,
        redis=redis
    )