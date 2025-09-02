from pydantic import BaseModel


class BehaviorSchema(BaseModel):
  name: str
  

class BehaviorResponse(BaseModel):
  id: int
  name: str
  created_at: str
  
class BehaviorUpdateSchema(BaseModel):
  name: str
