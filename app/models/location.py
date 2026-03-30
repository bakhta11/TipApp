from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from geoalchemy2 import Geography
from geoalchemy2.shape import to_shape
from app.db.database import Base
import uuid


class Location(Base):
    __tablename__ = "locations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String, nullable=False, unique=True)
    coordinates = Column(Geography('POINT', srid=4326), nullable=False)

    @property
    def latitude(self):
        return to_shape(self.coordinates).y

    @property
    def longitude(self):
        return to_shape(self.coordinates).x
