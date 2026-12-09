
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.interfaces.unit_of_work import UnitOfWork
from app.database.unit_of_work import SQLAlchemyUnitOfWork



def get_unit_of_work(
    session: AsyncSession
) -> UnitOfWork:
    return SQLAlchemyUnitOfWork(session=session)