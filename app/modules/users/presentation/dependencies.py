
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.users.domain.interface_repository import UserRepository
from app.modules.users.infrastructure.repository import SQLAlchemyUserRepository



def get_user_repository(
    session: AsyncSession
) -> UserRepository:
    return SQLAlchemyUserRepository(session=session)