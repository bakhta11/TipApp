
#from sqlalchemy import Column, Integer, Float, String, ForeignKey
#from app.db.database import Base

#class Tip(Base):
#    __tablename__ = "tips"

#    id = Column(Integer, primary_key=True, index=True)
#    amount = Column(Float, nullable=False)
#    status = Column(String, default="pending")

#    sender_id = Column(Integer, ForeignKey("users.id"))
#    receiver_id = Column(Integer, ForeignKey("users.id"))


from sqlalchemy import Column, Integer, Float, String, ForeignKey, Enum
from app.db.database import Base
import enum


class TipStatus(enum.Enum):
    pending = "pending"
    completed = "completed"
    failed = "failed"


class Tip(Base):
    __tablename__ = "tips"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    status = Column(Enum(TipStatus), default=TipStatus.pending)

    sender_id = Column(Integer, ForeignKey("users.id"))
    receiver_id = Column(Integer, ForeignKey("users.id"))