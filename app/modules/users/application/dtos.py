
from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID

from app.shared.utils.utc_time import utc_now



@dataclass
class UserSignupDTO:
    email: str
    password: str


@dataclass
class UserUpdateEmailDTO:
    email: str


@dataclass
class UserUpdatePasswordDTO:
    password: str


@dataclass
class UserResponseDTO:
    id: UUID
    email: str
    is_active: bool
    created_at: datetime
    updated_at: datetime