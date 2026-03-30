from pydantic import BaseModel

class TipCreate(BaseModel):
    receiver_id: int
    amount: float


class TipResponse(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    amount: float
    status: str

    class Config:
        from_attributes = True  # ✅ Pydantic v2 fix