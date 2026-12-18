from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.title import TitleCreate, TitleResponse, TitleUpdate
from app.services import title_service

router = APIRouter(
    prefix="/titles",
    tags=["Movie and TV Show Management"],
)


@router.post(
    "/",
    response_model=TitleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_title(
    title: TitleCreate,
    db: Session = Depends(get_db),
):
    return title_service.create_title(db, title)


@router.get("/", response_model=list[TitleResponse])
def get_titles(db: Session = Depends(get_db)):
    return title_service.get_titles(db)


@router.get("/{title_id}", response_model=TitleResponse)
def get_title(
    title_id: int,
    db: Session = Depends(get_db),
):
    title = title_service.get_title(db, title_id)
    if title is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Title not found",
        )
    return title


@router.put("/{title_id}", response_model=TitleResponse)
def update_title(
    title_id: int,
    title: TitleUpdate,
    db: Session = Depends(get_db),
):
    updated_title = title_service.update_title(db, title_id, title)
    if updated_title is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Title not found",
        )
    return updated_title


@router.delete("/{title_id}", status_code=status.HTTP_200_OK)
def delete_title(
    title_id: int,
    db: Session = Depends(get_db),
):
    deleted = title_service.delete_title(db, title_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Title not found",
        )
    return {"message": "Title deleted successfully"}
