from sqlalchemy.orm import Session

from app.models.title import Title
from app.schemas.title import TitleCreate, TitleUpdate


def create_title(db: Session, title_data: TitleCreate) -> Title:
    title = Title(**title_data.model_dump())
    db.add(title)
    db.commit()
    db.refresh(title)
    return title


def get_titles(db: Session) -> list[Title]:
    return db.query(Title).order_by(Title.id).all()


def get_title(db: Session, title_id: int) -> Title | None:
    return db.query(Title).filter(Title.id == title_id).first()


def update_title(
    db: Session,
    title_id: int,
    title_data: TitleUpdate,
) -> Title | None:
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
    title = get_title(db, title_id)
    if title is None:
        return False

    db.delete(title)
    db.commit()
    return True
