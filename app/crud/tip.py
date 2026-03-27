from sqlalchemy.orm import Session
from app.models.tip import Tip, TipStatus

def create_tip(db: Session, sender_id: int, receiver_id: int, amount: float):
    tip = Tip(sender_id=sender_id, receiver_id=receiver_id, amount=amount, status=TipStatus.pending)
    db.add(tip)
    db.commit()
    db.refresh(tip)
    return tip
