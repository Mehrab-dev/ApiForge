
from uuid import UUID

from app.modules.users.domain.interface_repositories import UserRepository
from app.shared.interface.unit_of_work import UnitOfWork
from app.shared.interface.password import PasswordHasher
from app.modules.auth.infrastructure.tokens import generate_access_token, generate_refresh_token
from app.modules.auth.application.dtos import (
    AuthLoginDTO,
    AuthResponseDTO
)

from app.shared.exceptions.exceptions import (
    UnauthorizedException,
    ForbiddenException
)




class AuthService:
    def __init__(self, user_repository: UserRepository, uow: UnitOfWork, hasher: PasswordHasher):
        self.user_repository = user_repository
        self.uow = uow
        self.hasher = hasher


    async def login(
        self,
        *,
        payload: AuthLoginDTO
    ) -> AuthResponseDTO:
        try:
            user = await self.user_repository.get_by_email(email=payload.email)
            if not user:
                raise UnauthorizedException(
                    message="Incorrect email or password."
                )

            if not self.hasher.verify(password=payload.password, password_hashed=user.password):
                raise UnauthorizedException(
                    message="Incorrect email or password."
                )

            if not user.is_active:
                raise ForbiddenException(
                    message="You currently do not have access to your account because it is not active."
                )

            access_token = generate_access_token(user_id=user.id)
            refresh_token = generate_refresh_token()

            return AuthResponseDTO(
                access_token=access_token,
                refresh_token=refresh_token
            )

        except Exception:
            await self.uow.rollback()
            raise



    async def logout(
        self,
        *,
        user_id: UUID
    ) -> None:
        pass