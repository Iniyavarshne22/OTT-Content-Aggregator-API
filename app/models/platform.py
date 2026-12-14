
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.associations import title_platforms


class Platform(Base):
    __tablename__ = "platforms"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    website: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    titles = relationship(
        "Title",
        secondary=title_platforms,
        back_populates="platforms"
    )
