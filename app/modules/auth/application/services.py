
from app.modules.auth.domain.interface_repository import RefreshTokenRepository
from app.shared.interfaces.unit_of_work import UnitOfWork
from app.modules.auth.application.dtos import AuthLoginDTO, AuthResponseDTO
from app.modules.auth.infrastructure.tokens import generate_access_token, generate_refresh_token
from app.shared.interfaces.interface_password import PasswordHasher
from app.shared.exceptions.exceptions import (
    UnauthorizedException,
    ForbiddenException
)

from app.modules.users.domain.interface_repository import UserRepository



class AuthService:
    def __init__(self, uow: UnitOfWork, user_repository: UserRepository, hasher: PasswordHasher, redis: RefreshTokenRepository):
        self.uow = uow
        self.user_repository = user_repository
        self.hasher = hasher
        self.redis = redis


    async def login(
        self,
        *,
        payload: AuthLoginDTO
    ) -> AuthResponseDTO:
        user = await self.user_repository.get_by_email(email=payload.email)
        if user is None:
            raise UnauthorizedException(
            message="incorrect email or password."
        )

        if not self.hasher.verify(password=payload.password, hashed_password=user.password):
            raise UnauthorizedException(
                message="incorrect email or password."
            )

        if not user.is_active:
            raise ForbiddenException(
                message="Your account is inactive. please active your account first."
            )

        access_token = generate_access_token(user_id=user.id)
        refresh_token = generate_refresh_token()

        await self.redis.create(refresh_token=refresh_token, user_id=user.id)

        return AuthResponseDTO(
            access_token=access_token,
            refresh_token=refresh_token
        )



    async def logout(
        self,
        *,
        token: str
    ) -> None:
        await self.redis.delete(refresh_token=token)



    async def refresh_token(
        self,
        *,
        token: str
    ) -> AuthResponseDTO:
        user_id = await self.redis.get_user_id(refresh_token=token)
        if user_id is None:
            raise UnauthorizedException(
                message="refresh token not found. please login again."
            )
        
        new_access_token = generate_access_token(user_id=user_id)
        new_refresh_token = generate_refresh_token()

        await self.redis.delete(refresh_token=token)

        await self.redis.create(
            refresh_token=new_refresh_token,
            user_id=user_id
        )

        return AuthResponseDTO(
            access_token=new_access_token,
            refresh_token=new_refresh_token
        )