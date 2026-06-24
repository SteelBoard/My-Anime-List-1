from sqlalchemy import ForeignKey, UniqueConstraint, Enum, func
from sqlalchemy.orm import mapped_column, Mapped
from src.core import Base
from typing import Optional, List
from src.enums import Bookmarks
from datetime import datetime



class UserAnime(Base):
    __tablename__ = "user_animes"
    __table_args__ = (
        UniqueConstraint("user_id", "title_id", name="unique_user_anime"),
    )
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    watch_status: Mapped["Bookmarks"] = mapped_column(Enum(Bookmarks), default=Bookmarks.PLAN_TO_WATCH)
    user_score: Mapped[Optional[int]] = mapped_column(nullable=True)
    episodes_watched: Mapped[int] = mapped_column(default=0)
    
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), server_onupdate=func.now())
    
    user_id: Mapped[int] = mapped_column(ForeignKey(
        "users.id", ondelete="CASCADE"),
         index=True
    )
    title_id: Mapped[int] = mapped_column(ForeignKey(
        "anime_titles.id", ondelete="CASCADE"),
         index=True
    )