
from sqlalchemy.ext.asyncio import AsyncSession

from typing import Self
from types import TracebackType

from app.shared.interfaces.unit_of_work import UnitOfWork



class SQLAlchemyUnitOfWork(UnitOfWork):
    def __init__(self, session: AsyncSession):
        self.session = session


    async def commit(self) -> None:
        await self.session.commit()


    async def rollback(self) -> None:
        await self.session.rollback()


    async def __aenter__(self) -> Self:
        return self


    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None
    ) -> None:
        try:
            if exc_type is not None:
                await self.session.rollback()
                
        finally:
            await self.session.aclose()