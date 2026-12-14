
from sqlalchemy.orm import Session

from app.models.title import Title
from app.models.genre import Genre


def add_genre_to_title(db: Session, title_id: int, genre_id: int):
    title = db.query(Title).filter(
        Title.id == title_id
    ).first()

    if title is None:
        return "title_not_found", None

    genre = db.query(Genre).filter(
        Genre.id == genre_id
    ).first()

    if genre is None:
        return "genre_not_found", None

    if any(existing.id == genre_id for existing in title.genres):
        return "already_associated", None

    title.genres.append(genre)

    db.commit()
    db.refresh(title)

    return "success", genre


def get_title_genres(db: Session, title_id: int):
    title = db.query(Title).filter(
        Title.id == title_id
    ).first()

    if title is None:
        return None

    return title.genres


def remove_genre_from_title(db: Session, title_id: int, genre_id: int):
    title = db.query(Title).filter(
        Title.id == title_id
    ).first()

    if title is None:
        return "title_not_found"

    genre = db.query(Genre).filter(
        Genre.id == genre_id
    ).first()

    if genre is None:
        return "genre_not_found"

    if not any(existing.id == genre_id for existing in title.genres):
        return "not_associated"

    title.genres.remove(genre)

    db.commit()

    return "success"
