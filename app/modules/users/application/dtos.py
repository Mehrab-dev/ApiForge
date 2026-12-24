
from dataclasses import dataclass
from uuid import UUID
from datetime import datetime


@dataclass
class UserSignupDTO:
    email: str
    password: str


@dataclass
class UserUpdateEmailDTO:
    new_email: str


@dataclass
class UserUpdatePasswordDTO:
    new_password: str


@dataclass
class UserResponseDTO:
    id: UUID
    email: str
    is_active: bool
    created_at: datetime
    updated_at: datetime