from sqlalchemy.orm import Session
from geoalchemy2.elements import WKTElement
from app.models.location import Location


def create_location(db: Session, name: str, latitude: float, longitude: float):
    if db.query(Location).filter(Location.name.ilike(name)).first():
        return None
    coords = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
    loc = Location(name=name, coordinates=coords)
    db.add(loc)
    db.commit()
    db.refresh(loc)
    return loc


def get_location_by_name(db: Session, name: str):
    return db.query(Location).filter(Location.name.ilike(f"%{name}%")).first()


def get_locations(db: Session, skip: int = 0, limit: int = 20):
    return db.query(Location).offset(skip).limit(limit).all()
