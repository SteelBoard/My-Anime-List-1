from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column
from enum import Enum
from src.core import Base
from datetime import datetime
from src.enums import RoleUsers


class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    login: Mapped[str] = mapped_column(unique=True)
    role: Mapped["RoleUsers"] = mapped_column(Enum(RoleUsers), default=RoleUsers.USER)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    
    is_block: Mapped[bool] = mapped_column(default=False)
    
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), server_onupdate=func.now())
    
    