
from sqlalchemy  import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.modules.users.domain.entities import User
from app.modules.users.domain.interface_repository import UserRepository
from app.modules.users.infrastructure.mappers import UserMapper
from app.modules.users.infrastructure.models import UserModel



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

        await self.session.flush()

        return UserMapper.to_domain(model=model)



    async def get_by_email(
        self,
        *,
        email: str
    ) -> User | None:
        statement = select(UserModel).where(
            UserModel.email == email
        )
        result = await self.session.execute(statement=statement)
        model = result.scalar_one_or_none()
        if model is None:
            return None

        return UserMapper.to_domain(model=model)



    async def get_by_id(
        self,
        *,
        user_id: UUID
    ) -> User | None:
        statement = select(UserModel).where(
            UserModel.id == user_id
        )
        result = await self.session.execute(statement=statement)
        model = result.scalar_one_or_none()
        if model is None:
            return None

        return UserMapper.to_domain(model=model)



    async def update_email(
        self,
        *,
        user_id: UUID,
        new_email: str
    ) -> User | None:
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



    async def update_password(
        self,
        *,
        user_id: UUID,
        new_password: str
    ) -> User | None:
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



    async def delete(
        self,
        *,
        user_id: UUID
    ) -> None:
        statement = select(UserModel).where(
            UserModel.id == user_id
        )
        result = await self.session.execute(statement=statement)
        model = result.scalar_one_or_none()
        if model is None:
            return None

        await self.session.delete(model)
        await self.session.flush()
        