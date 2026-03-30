from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.schemas.tip import TipCreate, TipResponse
from app.crud.tip import create_tip
from app.models.user import User
from app.core.security import get_current_user  # 🔐 JWT

router = APIRouter(prefix="/tips", tags=["tips"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔐 PROTECTED ROUTE
@router.post("/", response_model=TipResponse)
def create_tip_route(
    tip: TipCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # 🔐 აქ მოდის logged-in user
):
    # 🔹 sender ავტომატურად არის current_user
    sender = current_user

    # 🔹 check receiver exists
    receiver = db.query(User).filter(User.id == tip.receiver_id).first()
    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver not found")

    if sender.id == receiver.id:
        raise HTTPException(status_code=400, detail="You can't tip yourself")

    return create_tip(
        db,
        sender_id=sender.id,
        receiver_id=tip.receiver_id,
        amount=tip.amount,
        status="pending"
    )