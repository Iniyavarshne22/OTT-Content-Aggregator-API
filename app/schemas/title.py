from pydantic import BaseModel, ConfigDict, Field, field_validator


class TitleCreate(BaseModel):
    """Fields required to create a movie or TV show."""

    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    release_year: int | None = Field(default=None, ge=1888, le=2100)
    content_type: str = Field(min_length=1, max_length=50)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        """Remove unnecessary spaces and prevent blank titles."""
        value = value.strip()

        if not value:
            raise ValueError("Title name cannot be empty")

        return value


class TitleUpdate(BaseModel):
    """Fields that may be changed. Omitted fields remain unchanged."""

    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    release_year: int | None = Field(default=None, ge=1888, le=2100)
    content_type: str | None = Field(
        default=None, min_length=1, max_length=50
    )

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str | None) -> str | None:
        """Validate and clean title names during updates."""
        if value is not None:
            value = value.strip()

            if not value:
                raise ValueError("Title name cannot be empty")

        return value


class TitleResponse(BaseModel):
    """Data returned by the Title API."""

    id: int
    name: str
    description: str | None = None
    release_year: int | None = None
    content_type: str

    model_config = ConfigDict(from_attributes=True)