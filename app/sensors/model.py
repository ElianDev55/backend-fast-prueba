import datetime
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.config.databse import Base


class SensorModel(Base):
  __tablename__ = "sensors"
  id = Column(Integer, primary_key=True, index=True)
  name = Column(String, index=True)
  created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
  is_deleted = Column(Boolean, default=False)
  behavior_id = Column(Integer, ForeignKey("behaviors.id"))
  behavior = relationship("BehaviorModel" , back_populates="sensors")
