from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.search_service import search_titles


router = APIRouter(
    prefix="/titles",
    tags=["Search and Filtering"]
)


@router.get("/search")
def search_titles_api(
    name: str | None = Query(default=None),
    genre: str | None = Query(default=None),
    year: int | None = Query(default=None),
    platform: str | None = Query(default=None),
    db: Session = Depends(get_db)
):
    results = search_titles(
        db=db,
        name=name,
        genre=genre,
        year=year,
        platform=platform
    )

    return [
        {
            "id": title.id,
            "name": title.name,
            "description": title.description,
            "release_year": title.release_year,
            "content_type": title.content_type,
            "genres": [
                item.name for item in title.genres
            ],
            "platforms": [
                item.name for item in title.platforms
            ]
        }
        for title in results
    ]