from sqlalchemy.orm import Session
from app.models.tip import Tip, TipStatus

def create_tip(db, sender_id, receiver_id, amount, status=TipStatus.pending):
    tip = Tip(
        sender_id=sender_id,
        receiver_id=receiver_id,
        amount=amount,
        status=status
    )
    db.add(tip)
    db.commit()
    db.refresh(tip)
    return tip
