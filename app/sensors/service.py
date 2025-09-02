from sqlalchemy import null
from sqlalchemy.orm import Session
from app.behaviors.model import BehaviorModel
from app.sensors.model import SensorModel
from app.sensors.shema import SensorSchema


class SensorService:
  def __init__(self, db: Session):
    self.db = db

  def create_sensor(self, sensor: SensorSchema):
    try:
      sensor = SensorModel(name=sensor.name)
      self.db.add(sensor)
      self.db.commit()
      self.db.refresh(sensor)
      self.db.close()
      return "Sensor created successfully"
    except Exception as e:
      print(e)
      return "Sensor creation failed"
  
  def get_sensors(self):
    try:
      sensors = self.db.query(SensorModel).all()
      return sensors
    except Exception as e:
      print(e)
      return "Sensor retrieval failed"
    
  def get_by_id(self, id: int):
    try:
      sensor = self.db.query(SensorModel).join(BehaviorModel).filter(SensorModel.id == id , SensorModel.is_deleted == False).first()
      if not sensor:
        return None
      return sensor
    except Exception as e:
      print(e)
      return "Sensor retrieval failed"
  
  def get_by_idsWithBehavior(self, ids: list[int]):
    try:
      sensors = self.db.query(SensorModel).filter(SensorModel.id.in_(ids) , SensorModel.is_deleted == False).all()
      return sensors
    except Exception as e:
      print(e)
      return "Sensor retrieval failed"
  
  def update_sensor(self, id: int, sensor: SensorSchema):
    try:
      sensorIsExist = self.db.query(SensorModel).filter(SensorModel.id == id).first()
      if not sensorIsExist:
        return "Sensor not found"
      sensor_dic = sensor.model_dump(exclude_unset=True)
      self.db.query(SensorModel).filter(SensorModel.id == id).update(sensor_dic)
      self.db.commit()
      self.db.refresh(sensor)
      self.db.close()
      return "Sensor updated successfully"
    except Exception as e:
      print(e)
      return "Sensor update failed"
  
  def delete_soft_sensor(self, id: int):
    try:
      sensor = self.db.query(SensorModel).filter(SensorModel.id == id).first()
      sensor.is_deleted = True
      self.db.commit()
      self.db.refresh(sensor)
      self.db.close()
      return "Sensor deleted successfully"
    except Exception as e:
      print(e)
      return "Sensor deletion failed"
