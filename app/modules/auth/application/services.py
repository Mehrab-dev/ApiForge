
from sqlalchemy.exc import SQLAlchemyError

from app.shared.interfaces.unit_of_work import UnitOfWork
from app.modules.auth.application.dtos import AuthLoginDTO
from app.shared.interfaces.interface_password import PasswordHasher
from app.shared.exceptions.exceptions import (
    UnauthorizedException,
    InternalServerException,
    ForbiddenException
)

from app.modules.users.domain.interface_repository import UserRepository



class AuthService:
    def __init__(self, uow: UnitOfWork, user_repository: UserRepository, hasher: PasswordHasher):
        self.uow = uow
        self.user_repository = user_repository
        self.hasher = hasher

    async def login(
        self,
        *,
        payload: AuthLoginDTO
    ):
        try:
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

            return user

        except SQLAlchemyError as exc:
            await self.uow.rollback()
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc