import enum
from datetime import datetime
from sqlalchemy import Boolean, DateTime, Enum,Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class ROle(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"
    SUPERADMIN = "superadmin"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key = True, index = True)
    email: Mapped[str] = mapped_column(String(255), unique = True, index = True, nullable = False)
    full_name: Mapped[str] = mapped_column(String(100), nullable = False, index = True, unique = False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable = False)
    role: Mapped[ROle] = mapped_column(Enum(ROle), default = ROle.USER, nullable = False)
    is_active: Mapped[bool] = mapped_column(Boolean, default = True, nullable = False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone = True), server_default = func.now(), nullable = False)
    