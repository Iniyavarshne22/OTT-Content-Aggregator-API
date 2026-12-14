from pydantic import BaseModel, ConfigDict


class PlatformCreate(BaseModel):
    name: str
    website: str | None = None


class PlatformResponse(BaseModel):
    id: int
    name: str
    website: str | None = None

    model_config = ConfigDict(from_attributes=True)