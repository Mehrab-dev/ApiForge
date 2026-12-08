
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.core.config import settings


async_engine = create_async_engine(
    settings.SQLALCHEMY_DATABASE_URL,
    echo=False
)

AsyncSessionMaker = async_sessionmaker(class_=AsyncSession, autoflush=False, expire_on_commit=False, bind=async_engine)


async def get_database_session():
    async with AsyncSessionMaker() as session:
        yield session