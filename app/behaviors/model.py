import datetime
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.config.databse import Base


class BehaviorModel(Base):
  __tablename__ = "behaviors"
  id = Column(Integer, primary_key=True, index=True)
  name = Column(String, index=True)
  created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
  is_deleted = Column(Boolean, default=False)
  sensors = relationship("SensorModel")
