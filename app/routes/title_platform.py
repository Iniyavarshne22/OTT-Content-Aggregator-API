
from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.platform import PlatformResponse
from app.services import title_platform_service

router = APIRouter(
    prefix="/titles",
    tags=["Movie–Platform Associations"]
)


@router.post("/{title_id}/platforms/{platform_id}")
def add_platform(
    title_id: int = Path(..., gt=0),
    platform_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    status, platform = title_platform_service.add_platform_to_title(
        db, title_id, platform_id
    )

    if status == "title_not_found":
        raise HTTPException(status_code=404, detail="Title not found")

    if status == "platform_not_found":
        raise HTTPException(status_code=404, detail="Platform not found")

    if status == "already_associated":
        raise HTTPException(
            status_code=409,
            detail="Platform is already associated with this title"
        )

    return {
        "message": "Platform associated with title successfully",
        "platform": PlatformResponse.model_validate(platform)
    }


@router.get("/{title_id}/platforms", response_model=list[PlatformResponse])
def get_platforms_for_title(
    title_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    platforms = title_platform_service.get_title_platforms(db, title_id)

    if platforms is None:
        raise HTTPException(status_code=404, detail="Title not found")

    return platforms


@router.delete("/{title_id}/platforms/{platform_id}")
def remove_platform(
    title_id: int = Path(..., gt=0),
    platform_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    status = title_platform_service.remove_platform_from_title(
        db, title_id, platform_id
    )

    if status == "title_not_found":
        raise HTTPException(status_code=404, detail="Title not found")

    if status == "platform_not_found":
        raise HTTPException(status_code=404, detail="Platform not found")

    if status == "not_associated":
        raise HTTPException(
            status_code=404,
            detail="Platform is not associated with this title"
        )

    return {"message": "Platform removed from title successfully"}
