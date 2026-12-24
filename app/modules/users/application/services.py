
from uuid import UUID

from app.modules.users.domain.interface_repositories import UserRepository
from app.shared.interface.unit_of_work import UnitOfWork
from app.modules.users.domain.entities import User
from app.modules.users.application.dtos import (
    UserSignupDTO,
    UserUpdateEmailDTO,
    UserUpdatePasswordDTO,
    UserResponseDTO
)

from app.shared.exceptions.exceptions import (
    ConflictException,
    NotFoundException
)




class UserService:
    def __init__(self, repository: UserRepository, uow: UnitOfWork):
        self.repository = repository
        self.uow = uow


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
                password=payload.password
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

        except Exception:
            await self.uow.rollback()
            raise



    async def get_info(
        self,
        *,
        user_id: UUID
    ) -> UserResponseDTO:
        user = await self.repository.get_by_id(user_id=user_id)
        if not user:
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



    async def update_email(
        self,
        *,
        user_id: UUID,
        payload: UserUpdateEmailDTO
    ) -> UserResponseDTO:
        try:

            # update email
            updated_user = await self.repository.update_email(user_id=user_id, new_email=payload.new_email)
            if not updated_user:
                raise NotFoundException(
                    message="user with this id not found."
                )
            
            await self.uow.commit()

            return UserResponseDTO(
                id=updated_user.id,
                email=updated_user.email,
                is_active=updated_user.is_active,
                created_at=updated_user.created_at,
                updated_at=updated_user.updated_at
            )

        except Exception:
            await self.uow.rollback()
            raise



    async def update_password(
        self,
        *,
        user_id: UUID,
        payload: UserUpdatePasswordDTO
    ) -> UserResponseDTO:
        try:

            # update password
            updated_user = await self.repository.update_password(user_id=user_id, new_password=payload.new_password)
            if not updated_user:
                raise NotFoundException(
                    message="user with this id not found."
                )
            
            await self.uow.commit()

            return UserResponseDTO(
                id=updated_user.id,
                email=updated_user.email,
                is_active=updated_user.is_active,
                created_at=updated_user.created_at,
                updated_at=updated_user.updated_at
            )

        except Exception:
            await self.uow.rollback()
            raise



    async def delete(
        self,
        *,
        user_id: UUID
    ) -> bool:
        try:
            user = await self.repository.get_by_id(user_id=user_id)
            if not user:
                raise NotFoundException(
                    message="user with this id not found"
                )

            deleted_user = await self.repository.delete(user_id=user_id)
            if not deleted_user:
                raise NotFoundException(
                    message="user with this id not found."
                )
            
            await self.uow.commit()

            return True

        except Exception:
            await self.uow.rollback()
            raise