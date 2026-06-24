from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Enum, String, Integer, text
from src.core import Base
from typing import Optional
from datetime import date
from src.enums import TypeAnime, StatusAnime


class AnimeTitle(Base):
    __tablename__ = "anime_titles"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title_en: Mapped[str]
    title_jp: Mapped[Optional[str]] = mapped_column(nullable=True)
    title_rus: Mapped[Optional[str]] = mapped_column(nullable=True)
    type_anime: Mapped["TypeAnime"] = mapped_column(Enum(TypeAnime), default=TypeAnime.TV_SERIES)
    episodes: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    status_anime: Mapped["StatusAnime"] = mapped_column(Enum(StatusAnime), default=StatusAnime.COMPLETED)
    description: Mapped[str] = mapped_column(String)
    
    start_date: Mapped[Optional[date]] = mapped_column(nullable=True)
    end_date: Mapped[Optional[date]] = mapped_column(nullable=True)
    
    #Сделать тригер для верного вычисления оценки 
    mean_score: Mapped[Optional[float]]