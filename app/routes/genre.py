
from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.schemas.genre import GenreCreate, GenreResponse
from app.services import genre_service

router = APIRouter(
    prefix="/genres",
    tags=["Genre Management"]
)


@router.post("/", response_model=GenreResponse, status_code=201)
def create_genre(
    genre: GenreCreate,
    db: Session = Depends(get_db)
):
    try:
        return genre_service.create_genre(
            db,
            genre.name
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Genre already exists"
        )


@router.get("/", response_model=list[GenreResponse])
def get_genres(db: Session = Depends(get_db)):
    return genre_service.get_genres(db)


@router.get("/{genre_id}", response_model=GenreResponse)
def get_genre(
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    genre = genre_service.get_genre(db, genre_id)

    if genre is None:
        raise HTTPException(
            status_code=404,
            detail="Genre not found"
        )

    return genre


@router.put("/{genre_id}", response_model=GenreResponse)
def update_genre(
    genre: GenreCreate,
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    try:
        updated_genre = genre_service.update_genre(
            db,
            genre_id,
            genre.name
        )

        if updated_genre is None:
            raise HTTPException(
                status_code=404,
                detail="Genre not found"
            )

        return updated_genre

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Genre name already exists"
        )


@router.delete("/{genre_id}")
def delete_genre(
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    deleted_genre = genre_service.delete_genre(
        db,
        genre_id
    )

    if deleted_genre is None:
        raise HTTPException(
            status_code=404,
            detail="Genre not found"
        )

    return {
        "message": "Genre deleted successfully"
    }
