
from pwdlib import PasswordHash

from app.shared.interface.password import PasswordHasher



class PwdlibHash(PasswordHasher):
    def __init__(self):
        self.hasher = PasswordHash.recommended()


    def hash(self, password: str) -> str:
        return self.hasher.hash(password)


    def verify(self, password: str, password_hashed: str) -> bool:
        return self.hasher.verify(password, password_hashed)