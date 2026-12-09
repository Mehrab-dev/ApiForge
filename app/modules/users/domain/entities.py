
from dataclasses import dataclass, field

from uuid import UUID, uuid4
from datetime import datetime

from app.shared.utils.utc_time import utc_now



@dataclass
class User:
    email: str
    password: str
    is_active: bool = True
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=utc_now)
    updated_at: datetime = field(default_factory=utc_now)