
from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.associations import title_genres, title_platforms


class Title(Base):
    __tablename__ = "titles"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        index=True
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    release_year: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    content_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    genres = relationship(
        "Genre",
        secondary=title_genres,
        back_populates="titles"
    )

    platforms = relationship(
        "Platform",
        secondary=title_platforms,
        back_populates="titles"
    )
