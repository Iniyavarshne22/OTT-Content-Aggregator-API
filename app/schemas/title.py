from pydantic import BaseModel, ConfigDict, Field


class TitleCreate(BaseModel):
    """Fields required to create a movie or TV show."""

    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    release_year: int | None = Field(default=None, ge=1888, le=2100)
    content_type: str = Field(min_length=1, max_length=50)


class TitleUpdate(BaseModel):
    """Fields that may be changed. Omitted fields remain unchanged."""

    model_config = ConfigDict(str_strip_whitespace=True)

    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    release_year: int | None = Field(default=None, ge=1888, le=2100)
    content_type: str | None = Field(default=None, min_length=1, max_length=50)


class TitleResponse(BaseModel):
    """Data returned by the Title API."""

    id: int
    name: str
    description: str | None = None
    release_year: int | None = None
    content_type: str

    model_config = ConfigDict(from_attributes=True)