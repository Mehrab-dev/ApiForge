
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.interface.unit_of_work import UnitOfWork



class SQLAlchemyUnitOfWork(UnitOfWork):
    def __init__(self, session: AsyncSession):
        self.session = session


    async def commit(self) -> None:
        return await self.session.commit()


    async def rollback(self) -> None:
        return await self.session.rollback()