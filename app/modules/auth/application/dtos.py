
from dataclasses import dataclass


@dataclass
class AuthLoginDTO:
    email: str
    password: str


@dataclass
class AuthResponseDTO:
    access_token: str
    refresh_token: str