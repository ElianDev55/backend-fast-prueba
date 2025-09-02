from pydantic import BaseModel


class SimulateSchema(BaseModel):
  value: int
  function_name: str
