from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import mapped_column, Mapped
from src.core import Base
from typing import Optional, List
from datetime import datetime


class Review(Base):
    __tablename__ = "reviews"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    review_text: Mapped[str]
    is_spoiler: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), server_onupdate=func.now())
    
    user_anime_id: Mapped[int] = mapped_column(ForeignKey("user_animes.id", onupdate="CASCADE", ondelete="CASCADE"), index=True)
    