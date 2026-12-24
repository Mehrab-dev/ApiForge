
from abc import ABC, abstractmethod
from uuid import UUID

from app.modules.users.domain.entities import User



class UserRepository(ABC):
    @abstractmethod
    async def create(self, *, payload: User) -> User:
        ...

    @abstractmethod
    async def get_by_email(self, *, email: str) -> User | None:
        ...

    @abstractmethod
    async def get_by_id(self, *, user_id: UUID) -> User | None:
        ...

    @abstractmethod
    async def update_email(self, *, user_id: UUID, new_email: str) -> User  | None:
        ...

    @abstractmethod
    async def update_password(self, *, user_id: UUID, new_password: str) -> User | None:
        ...

    @abstractmethod
    async def delete(self, *, user_id: UUID) -> bool:
        ...