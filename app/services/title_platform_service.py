
from sqlalchemy.orm import Session

from app.models.title import Title
from app.models.platform import Platform


def add_platform_to_title(db: Session, title_id: int, platform_id: int):
    title = db.query(Title).filter(
        Title.id == title_id
    ).first()

    if title is None:
        return "title_not_found", None

    platform = db.query(Platform).filter(
        Platform.id == platform_id
    ).first()

    if platform is None:
        return "platform_not_found", None

    if any(existing.id == platform_id for existing in title.platforms):
        return "already_associated", None

    title.platforms.append(platform)

    db.commit()
    db.refresh(title)

    return "success", platform


def get_title_platforms(db: Session, title_id: int):
    title = db.query(Title).filter(
        Title.id == title_id
    ).first()

    if title is None:
        return None

    return title.platforms


def remove_platform_from_title(
    db: Session,
    title_id: int,
    platform_id: int
):
    title = db.query(Title).filter(
        Title.id == title_id
    ).first()

    if title is None:
        return "title_not_found"

    platform = db.query(Platform).filter(
        Platform.id == platform_id
    ).first()

    if platform is None:
        return "platform_not_found"

    if not any(existing.id == platform_id for existing in title.platforms):
        return "not_associated"

    title.platforms.remove(platform)

    db.commit()

    return "success"
