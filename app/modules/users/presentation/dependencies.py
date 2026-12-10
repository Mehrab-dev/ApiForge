
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.users.domain.interface_repository import UserRepository
from app.modules.users.infrastructure.repository import SQLAlchemyUserRepository
from app.modules.users.application.services import UserService
from app.shared.interfaces.unit_of_work import UnitOfWork
from app.shared.interfaces.interface_password import PasswordHasher

from app.database.dependencies import get_unit_of_work
from app.core.dependencies import get_password_hasher
from app.database.session import get_database_session



def get_user_repository(
    session: AsyncSession = Depends(get_database_session)
) -> UserRepository:
    return SQLAlchemyUserRepository(session=session)


def get_user_service(
    session: AsyncSession = Depends(get_database_session),
    uow: UnitOfWork = Depends(get_unit_of_work),
    hasher: PasswordHasher = Depends(get_password_hasher)
) -> UserService:
    repository = SQLAlchemyUserRepository(session=session)
    return UserService(repository=repository, uow=uow, hasher=hasher)