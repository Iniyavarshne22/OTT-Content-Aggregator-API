from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.title import Title
from app.models.genre import Genre
from app.models.platform import Platform


def search_titles(
    db: Session,
    name: str | None = None,
    genre: str | None = None,
    year: int | None = None,
    platform: str | None = None
):
    # Start building the database query
    statement = select(Title).options(
        selectinload(Title.genres),
        selectinload(Title.platforms)
    )

    # Search by title name
    if name and name.strip():
        statement = statement.where(
            Title.name.ilike(f"%{name.strip()}%")
        )

    # Filter by genre
    if genre and genre.strip():
        statement = statement.where(
            Title.genres.any(
                Genre.name.ilike(f"%{genre.strip()}%")
            )
        )

    # Filter by release year
    if year is not None:
        statement = statement.where(
            Title.release_year == year
        )

    # Filter by OTT platform
    if platform and platform.strip():
        statement = statement.where(
            Title.platforms.any(
                Platform.name.ilike(f"%{platform.strip()}%")
            )
        )

    # Execute query and return results
    results = db.scalars(
        statement.order_by(Title.name)
    ).all()

    return results