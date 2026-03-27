from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.location import LocationCreate
from app.crud.location import create_location

router = APIRouter(prefix="/locations", tags=["locations"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(location: LocationCreate, db: Session = Depends(get_db)):
    return create_location(db, location.name, location.latitude, location.longitude)
