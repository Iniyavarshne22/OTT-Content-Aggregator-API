
from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.genre import GenreResponse
from app.services import title_genre_service

router = APIRouter(
    prefix="/titles",
    tags=["Movie–Genre Associations"]
)


@router.post("/{title_id}/genres/{genre_id}")
def add_genre(
    title_id: int = Path(..., gt=0),
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    status, genre = title_genre_service.add_genre_to_title(
        db, title_id, genre_id
    )

    if status == "title_not_found":
        raise HTTPException(status_code=404, detail="Title not found")

    if status == "genre_not_found":
        raise HTTPException(status_code=404, detail="Genre not found")

    if status == "already_associated":
        raise HTTPException(
            status_code=409,
            detail="Genre is already associated with this title"
        )

    return {
        "message": "Genre associated with title successfully",
        "genre": GenreResponse.model_validate(genre)
    }


@router.get("/{title_id}/genres", response_model=list[GenreResponse])
def get_genres_for_title(
    title_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    genres = title_genre_service.get_title_genres(db, title_id)

    if genres is None:
        raise HTTPException(status_code=404, detail="Title not found")

    return genres


@router.delete("/{title_id}/genres/{genre_id}")
def remove_genre(
    title_id: int = Path(..., gt=0),
    genre_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    status = title_genre_service.remove_genre_from_title(
        db, title_id, genre_id
    )

    if status == "title_not_found":
        raise HTTPException(status_code=404, detail="Title not found")

    if status == "genre_not_found":
        raise HTTPException(status_code=404, detail="Genre not found")

    if status == "not_associated":
        raise HTTPException(
            status_code=404,
            detail="Genre is not associated with this title"
        )

    return {"message": "Genre removed from title successfully"}
