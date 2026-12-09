
from abc import ABC, abstractmethod
from uuid import UUID



class RefreshTokenRepository(ABC):
    @abstractmethod
    async def create(self, *, refresh_token: str, user_id: UUID, ttl: int = 3600*24*7) -> None:
        ...

    
    @abstractmethod
    async def get_user_id(self, *, refresh_token: str) -> UUID | None:
        ...


    @abstractmethod
    async def delete(self, *, refresh_token: str) -> None:
        ...