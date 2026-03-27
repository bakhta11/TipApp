from sqlalchemy import Column, Integer, Float, Enum, ForeignKey
from app.db.base import Base
import enum

class TipStatus(enum.Enum):
    pending = "pending"
    completed = "completed"
    failed = "failed"

class Tip(Base):
    __tablename__ = "tips"
    id = Column(Integer, primary_key=True)
    sender_id = Column(Integer, ForeignKey("users.id"))
    receiver_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    status = Column(Enum(TipStatus))
