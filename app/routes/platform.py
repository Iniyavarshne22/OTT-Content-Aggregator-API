from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.schemas.platform import PlatformCreate, PlatformResponse
from app.services import platform_service

router = APIRouter(
    prefix="/platforms",
    tags=["Platform Management"]
)


@router.post("/", response_model=PlatformResponse, status_code=201)
def create_platform(
    platform: PlatformCreate,
    db: Session = Depends(get_db)
):
    try:
        return platform_service.create_platform(
            db,
            platform.name,
            platform.website
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Platform already exists"
        )


@router.get("/", response_model=list[PlatformResponse])
def get_platforms(db: Session = Depends(get_db)):
    return platform_service.get_platforms(db)


@router.get("/{platform_id}", response_model=PlatformResponse)
def get_platform(
    platform_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    platform = platform_service.get_platform(db, platform_id)

    if platform is None:
        raise HTTPException(
            status_code=404,
            detail="Platform not found"
        )

    return platform


@router.put("/{platform_id}", response_model=PlatformResponse)
def update_platform(
    platform: PlatformCreate,
    platform_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    try:
        updated_platform = platform_service.update_platform(
            db,
            platform_id,
            platform.name,
            platform.website
        )

        if updated_platform is None:
            raise HTTPException(
                status_code=404,
                detail="Platform not found"
            )

        return updated_platform

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Platform name already exists"
        )


@router.delete("/{platform_id}")
def delete_platform(
    platform_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    deleted_platform = platform_service.delete_platform(
        db,
        platform_id
    )

    if deleted_platform is None:
        raise HTTPException(
            status_code=404,
            detail="Platform not found"
        )

    return {
        "message": "Platform deleted successfully"
    }