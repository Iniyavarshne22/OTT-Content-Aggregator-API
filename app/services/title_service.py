from sqlalchemy.orm import Session

from app.models.title import Title
from app.schemas.title import TitleCreate, TitleUpdate


def create_title(db: Session, title_data: TitleCreate) -> Title:
    """
    Create and store a new movie or TV show in the database.

    Args:
        db: Active database session.
        title_data: Validated details of the new title.

    Returns:
        The newly created title with database-generated values.
    """
    title = Title(**title_data.model_dump())
    db.add(title)
    db.commit()
    db.refresh(title)
    return title


def get_titles(db: Session) -> list[Title]:
    """
    Retrieve all movies and TV shows from the database.

    Args:
        db: Active database session.

    Returns:
        A list of all titles sorted by ID in ascending order.
    """
    return db.query(Title).order_by(Title.id).all()


def get_title(db: Session, title_id: int) -> Title | None:
    """
    Retrieve a specific movie or TV show using its unique ID.

    Args:
        db: Active database session.
        title_id: Unique identifier of the title.

    Returns:
        The requested title if found, otherwise None.
    """
    return db.query(Title).filter(Title.id == title_id).first()


def update_title(
    db: Session,
    title_id: int,
    title_data: TitleUpdate,
) -> Title | None:
    """
    Update an existing movie or TV show in the database.

    Only the fields explicitly provided are updated.

    Args:
        db: Active database session.
        title_id: Unique identifier of the title.
        title_data: Validated fields to update.

    Returns:
        The updated title if found, otherwise None.
    """
    title = get_title(db, title_id)
    if title is None:
        return None

    changes = title_data.model_dump(exclude_unset=True)
    for field, value in changes.items():
        setattr(title, field, value)

    db.commit()
    db.refresh(title)
    return title


def delete_title(db: Session, title_id: int) -> bool:
    """
    Delete a movie or TV show using its unique ID.

    Args:
        db: Active database session.
        title_id: Unique identifier of the title.

    Returns:
        True if the title is deleted successfully.
        False if the title does not exist.
    """
    title = get_title(db, title_id)
    if title is None:
        return False

    db.delete(title)
    db.commit()
    return True