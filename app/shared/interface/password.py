
from abc import abstractmethod, ABC



class PasswordHasher(ABC):
    @abstractmethod
    def hash(self, password: str) -> str:
        ...

    @abstractmethod
    def verify(self, password: str, password_hashed: str) -> bool:
        ...