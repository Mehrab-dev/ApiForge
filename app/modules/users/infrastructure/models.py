
from sqlalchemy import String, Boolean, DateTime, ForeignKey, UUID as Uuid
from sqlalchemy.orm import Mapped, mapped_column

from uuid import UUID, uuid4
from datetime import datetime

from app.database.base import Base
from app.shared.utils.utc_time import utc_now



class UserModel(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, nullable=False, default=uuid4)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)