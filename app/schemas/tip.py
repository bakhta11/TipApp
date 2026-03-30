from pydantic import BaseModel
from uuid import UUID


class TipCreate(BaseModel):
    receiver_id: UUID
    amount: float


class TipResponse(BaseModel):
    id: UUID
    sender_id: UUID
    receiver_id: UUID
    amount: float
    status: str

    class Config:
        from_attributes = True
