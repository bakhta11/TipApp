from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas.location import LocationCreate, LocationResponse
from app.crud.location import create_location, get_location_by_name, get_locations
from app.core.deps import get_db, get_current_user
from app.models.user import User

router = APIRouter(prefix="/locations", tags=["locations"])


@router.post("/", response_model=LocationResponse)
def create(location: LocationCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    loc = create_location(db, location.name, location.latitude, location.longitude)
    if not loc:
        raise HTTPException(status_code=400, detail="Location with this name already exists")
    return loc


@router.get("/", response_model=List[LocationResponse])
def list_locations(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return get_locations(db, skip=skip, limit=limit)


@router.get("/search", response_model=LocationResponse)
def search_by_name(name: str, db: Session = Depends(get_db)):
    location = get_location_by_name(db, name)
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    return location
