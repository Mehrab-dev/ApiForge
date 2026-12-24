
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.users.application.services import UserService
from app.modules.users.domain.interface_repositories import UserRepository
from app.shared.interface.unit_of_work import UnitOfWork
from app.modules.users.infrastructure.repository import SQLAlchemyUserRepository

from app.shared.dependencies import get_unit_of_work
from app.database.session import get_database_session


def get_user_repository(
    session: AsyncSession = Depends(get_database_session)
) -> UserRepository:
    return SQLAlchemyUserRepository(session=session)



def get_user_service(
        repository: UserRepository = Depends(get_user_repository),
        uow: UnitOfWork = Depends(get_unit_of_work)
    
) -> UserService:
    return UserService(repository=repository, uow=uow)