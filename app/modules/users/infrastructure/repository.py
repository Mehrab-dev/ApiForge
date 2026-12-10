
from sqlalchemy  import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.modules.users.domain.entities import User
from app.modules.users.domain.interface_repository import UserRepository
from app.modules.users.infrastructure.mappers import UserMapper
from app.modules.users.infrastructure.models import UserModel
from app.shared.exceptions.exceptions import InternalServerException



class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        *,
        payload: User
    ) -> User:
        try:
            model = UserMapper.to_model(entity=payload)
            self.session.add(model)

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
        try:
            statement = select(UserModel).where(
                UserModel.email == email
            )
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
        try:
            statement = select(UserModel).where(
                UserModel.id == user_id
            )
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

            return UserMapper.to_domain(model=model)

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            )from exc



    async def update_email(
        self,
        *,
        user_id: UUID,
        new_email: str
    ) -> User | None:
        try:
            statement = select(UserModel).where(
                UserModel.id == user_id
            )
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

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
        try:
            statement = select(UserModel).where(
                UserModel.id == user_id
            )
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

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
    ) -> None:
        try:
            statement = select(UserModel).where(
                UserModel.id == user_id
            )
            result = await self.session.execute(statement=statement)
            model = result.scalar_one_or_none()
            if model is None:
                return None

            await self.session.delete(model)
            await self.session.flush()

        except SQLAlchemyError as exc:
            raise InternalServerException(
                message="An unexpected database error occurred."
            ) from exc
        