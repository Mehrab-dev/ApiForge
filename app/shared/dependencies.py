
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.unit_of_work import SQLAlchemyUnitOfWork
from app.shared.interface.unit_of_work import UnitOfWork

from app.database.session import get_database_session



def get_unit_of_work(
    session: AsyncSession = Depends(get_database_session)
) -> UnitOfWork:
    return SQLAlchemyUnitOfWork(session=session)