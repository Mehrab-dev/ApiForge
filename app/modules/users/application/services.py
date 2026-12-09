
from sqlalchemy.exc import SQLAlchemyError

from uuid import UUID

from app.shared.interfaces.unit_of_work import UnitOfWork
from app.modules.users.domain.entities import User
from app.modules.users.domain.interface_repository import UserRepository
from app.shared.utils.utc_time import utc_now
from app.shared.interfaces.interface_password import PasswordHasher
from app.modules.users.application.dtos import (
    UserSignupDTO,
    UserUpdateEmailDTO,
    UserUpdatePasswordDTO,
    UserResponseDTO
)
from app.shared.exceptions.exceptions import (
    ConflictException,
    NotFoundException,
    InternalServerException
)



class UserService:
    def __init__(self, repository: UserRepository, uow: UnitOfWork, hasher: PasswordHasher):
        self.uow = uow
        self.repository = repository
        self.hasher = hasher


    async def signup(
        self,
        *,
        payload: UserSignupDTO
    ) -> UserResponseDTO:
        try:
            user = await self.repository.get_by_email(email=payload.email)
            if user:
                raise ConflictException(
                    message="user with this email already exists."
                )

            entity_payload = User(
                email=payload.email,
                password=self.hasher.hash(password=payload.password)
            )
            new_user = await self.repository.create(payload=entity_payload)
            await self.uow.commit()

            return UserResponseDTO(
                id=new_user.id,
                email=new_user.email,
                is_active=new_user.is_active,
                created_at=new_user.created_at,
                updated_at=new_user.updated_at
            )

        except SQLAlchemyError as exc:
            await self.uow.rollback()
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def get_info(
        self,
        *,
        user_id: UUID
    ) -> UserResponseDTO:
        try:
            user = await self.repository.get_by_id(user_id=user_id)
            if user is None:
                raise NotFoundException(
                    message="user with this id not found."
                )

            return UserResponseDTO(
                id=user.id,
                email=user.email,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at
            )

        except SQLAlchemyError as exc:
            await self.uow.rollback()
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def update_email(
        self,
        *,
        user_id: UUID,
        payload: UserUpdateEmailDTO
    ) -> UserResponseDTO:
        try:
            user = await self.repository.get_by_id(user_id=user_id)
            if user is None:
                raise NotFoundException(
                    message="user with this id not found."
                )

            if payload.email != user.email:
                exists_user = await self.repository.get_by_email(email=payload.email)
                if exists_user:
                    raise ConflictException(
                        message="user with this email already exists."
                    )

                updated = await self.repository.update_email(user_id=user_id, new_email=payload.email)
                if updated is None:
                    raise NotFoundException(
                        message="user with this id not found."
                    )

                updated.updated_at = utc_now()
                await self.uow.commit()

            return UserResponseDTO(
                id=updated.id,
                email=updated.email,
                is_active=updated.is_active,
                created_at=updated.created_at,
                updated_at=updated.updated_at
            )

        except SQLAlchemyError as exc:
            await self.uow.rollback()
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def update_password(
        self,
        *,
        user_id: UUID,
        payload: UserUpdatePasswordDTO
    ) -> UserResponseDTO:
        try:
            user = await self.repository.get_by_id(user_id=user_id)
            if user is None:
                raise NotFoundException(
                    message="user with this id not found."
                )

            updated = await self.repository.update_password(user_id=user_id, new_password=self.hasher.hash(password=payload.password))
            if updated is None:
                raise NotFoundException(
                    message="user with this id not found."
                )

            updated.updated_at = utc_now()
            await self.uow.commit()

            return UserResponseDTO(
                id=updated.id,
                email=updated.email,
                is_active=updated.is_active,
                created_at=updated.created_at,
                updated_at=updated.updated_at
            )

        except SQLAlchemyError as exc:
            await self.uow.rollback()
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def delete(
        self,
        *,
        user_id: UUID
    ) -> None:
        try:
            user = await self.repository.get_by_id(user_id=user_id)
            if user is None:
                raise NotFoundException(
                    message="user with this id not found."
                )

            await self.repository.delete(user_id=user_id)
            await self.uow.commit()

        except SQLAlchemyError as exc:
            await self.uow.rollback()
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc