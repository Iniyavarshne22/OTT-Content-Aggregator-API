from sqlalchemy.orm import Session

from app.models.platform import Platform


def create_platform(db: Session, name: str, website: str | None = None):
    platform = Platform(
        name=name,
        website=website
    )

    db.add(platform)
    db.commit()
    db.refresh(platform)

    return platform


def get_platforms(db: Session):
    return db.query(Platform).all()


def get_platform(db: Session, platform_id: int):
    return db.query(Platform).filter(
        Platform.id == platform_id
    ).first()


def update_platform(
    db: Session,
    platform_id: int,
    name: str,
    website: str | None
):
    platform = get_platform(db, platform_id)

    if platform is None:
        return None

    platform.name = name
    platform.website = website

    db.commit()
    db.refresh(platform)

    return platform


def delete_platform(db: Session, platform_id: int):
    platform = get_platform(db, platform_id)

    if platform is None:
        return None

    db.delete(platform)
    db.commit()

    return platform