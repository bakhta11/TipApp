from pydantic import BaseModel
from uuid import UUID


class LocationCreate(BaseModel):
    name: str
    latitude: float
    longitude: float


class LocationResponse(BaseModel):
    id: UUID
    name: str
    latitude: float
    longitude: float

    class Config:
        from_attributes = True
