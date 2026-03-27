from sqlalchemy.orm import Session
from app.models.location import Location

def create_location(db: Session, name: str, latitude: float, longitude: float):
    loc = Location(name=name, latitude=latitude, longitude=longitude)
    db.add(loc)
    db.commit()
    db.refresh(loc)
    return loc
