
from pydantic import BaseModel, ConfigDict, field_validator


class PlatformCreate(BaseModel):
    name: str
    website: str | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Platform name cannot be blank")

        return value


class PlatformResponse(BaseModel):
    id: int
    name: str
    website: str | None = None

    model_config = ConfigDict(from_attributes=True)
