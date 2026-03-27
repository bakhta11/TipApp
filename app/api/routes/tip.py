from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.tip import TipCreate
from app.crud.tip import create_tip

router = APIRouter(prefix="/tips", tags=["tips"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(tip: TipCreate, db: Session = Depends(get_db)):
    return create_tip(db, tip.sender_id, tip.receiver_id, tip.amount)
