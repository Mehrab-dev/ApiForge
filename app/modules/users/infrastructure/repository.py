
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from uuid import UUID

from app.modules.users.domain.interface_repositories import UserRepository
from app.modules.users.infrastructure.mappers import UserMapper
from app.modules.users.infrastructure.models import UserModel
from app.modules.users.domain.entities import User
from app.shared.exceptions.exceptions import (
    InternalServerException
)



class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session


    async def create(
        self,
        *,
        payload: User
    ) -> User:
        model = UserMapper.to_model(entity=payload)
        self.session.add(model)
        try:
            await self.session.flush()
            return UserMapper.to_domain(model=model)

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def get_by_email(
        self,
        *,
        email: str
    ) -> User | None:
        statement = select(UserModel).where(
            UserModel.email == email
        )
        try:
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

            return UserMapper.to_domain(model=model)

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def get_by_id(
        self,
        *,
        user_id: UUID
    ) -> User | None:
        statement = select(UserModel).where(
            UserModel.id == user_id
        )
        try:
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

            return UserMapper.to_domain(model=model)

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def update_email(
        self,
        *,
        user_id: UUID,
        new_email: str
    ) -> User | None:
        statement = select(UserModel).where(
            UserModel.id == user_id
        )
        try:
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

            # update email
            model.email = new_email

            await self.session.flush()

            return UserMapper.to_domain(model=model)

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def update_password(
        self,
        *,
        user_id: UUID,
        new_password: str
    ) -> User | None:
        statement = select(UserModel).where(
            UserModel.id == user_id
        )
        try:
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

            # update password
            model.password = new_password

            await self.session.flush()

            return UserMapper.to_domain(model=model)

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc



    async def delete(
        self,
        *,
        user_id: UUID
    ) -> bool:
        statement = select(UserModel).where(
            UserModel.id == user_id
        )
        try:
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return False

            await self.session.delete(model)
            await self.session.flush()

            return True

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc