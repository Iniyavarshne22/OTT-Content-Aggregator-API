
from fastapi import APIRouter, Depends, HTTPException, Path, status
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
    summary="Create a new movie or TV show",
    description=(
        "Add a new movie or TV show to the catalog "
        "using the provided title details."
    ),
    response_description="Title created successfully",
)
def create_title(
    title: TitleCreate,
    db: Session = Depends(get_db),
):
    return title_service.create_title(db, title)


@router.get(
    "/",
    response_model=list[TitleResponse],
    summary="Retrieve all movies and TV shows",
    description=(
        "Fetch all available movies and TV shows "
        "from the database, ordered by title ID."
    ),
    response_description="List of available titles",
)
def get_titles(db: Session = Depends(get_db)):
    return title_service.get_titles(db)


@router.get(
    "/{title_id}",
    response_model=TitleResponse,
    summary="Retrieve a title by ID",
    description=(
        "Retrieve the details of a specific movie "
        "or TV show using its unique title ID."
    ),
    response_description="Requested title details",
    responses={
        404: {"description": "Title not found"},
    },
)
def get_title(
    title_id: int = Path(
        ...,
        gt=0,
        description="Unique positive ID of the title",
    ),
    db: Session = Depends(get_db),
):
    title = title_service.get_title(db, title_id)

    if title is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Title not found",
        )

    return title


@router.put(
    "/{title_id}",
    response_model=TitleResponse,
    summary="Update an existing movie or TV show",
    description=(
        "Update the provided fields of an existing "
        "movie or TV show using its unique title ID."
    ),
    response_description="Title updated successfully",
    responses={
        404: {"description": "Title not found"},
    },
)
def update_title(
    title: TitleUpdate,
    title_id: int = Path(
        ...,
        gt=0,
        description="Unique positive ID of the title",
    ),
    db: Session = Depends(get_db),
):
    updated_title = title_service.update_title(
        db,
        title_id,
        title,
    )

    if updated_title is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Title not found",
        )

    return updated_title


@router.delete(
    "/{title_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete a movie or TV show",
    description=(
        "Remove an existing movie or TV show "
        "from the catalog using its unique title ID."
    ),
    response_description="Title deleted successfully",
    responses={
        404: {"description": "Title not found"},
    },
)
def delete_title(
    title_id: int = Path(
        ...,
        gt=0,
        description="Unique positive ID of the title",
    ),
    db: Session = Depends(get_db),
):
    deleted = title_service.delete_title(db, title_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Title not found",
        )

    return {"message": "Title deleted successfully"}
