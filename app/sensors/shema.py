from pydantic import BaseModel


class SensorSchema(BaseModel):
  name: str

class SensorResponse(BaseModel):
  id: int
  name: str
  created_at: str
  
class SensorUpdateSchema(SensorSchema):
  pass
