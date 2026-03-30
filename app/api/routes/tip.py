from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.tip import TipCreate, TipResponse
from app.crud.tip import create_tip
from app.models.user import User
from app.core.deps import get_db, get_current_user

router = APIRouter(prefix="/tips", tags=["tips"])


@router.post("/", response_model=TipResponse)
def create_tip_route(
    tip: TipCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    receiver = db.query(User).filter(User.id == tip.receiver_id).first()
    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver not found")

    if current_user.id == receiver.id:
        raise HTTPException(status_code=400, detail="You can't tip yourself")

    return create_tip(
        db,
        sender_id=current_user.id,
        receiver_id=tip.receiver_id,
        amount=tip.amount,
        status="pending"
    )
