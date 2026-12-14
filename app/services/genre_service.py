from sqlalchemy.orm import Session

from app.models.genre import Genre


def create_genre(db: Session, name: str):
    genre = Genre(name=name)

    db.add(genre)
    db.commit()
    db.refresh(genre)

    return genre


def get_genres(db: Session):
    return db.query(Genre).all()


def get_genre(db: Session, genre_id: int):
    return db.query(Genre).filter(
        Genre.id == genre_id
    ).first()


def update_genre(db: Session, genre_id: int, name: str):
    genre = get_genre(db, genre_id)

    if genre is None:
        return None

    genre.name = name

    db.commit()
    db.refresh(genre)

    return genre


def delete_genre(db: Session, genre_id: int):
    genre = get_genre(db, genre_id)

    if genre is None:
        return None

    db.delete(genre)
    db.commit()

    return genre