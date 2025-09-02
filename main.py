from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.databse import engine
from app.config.databse import Base
from app.behaviors.router import router as base_behavior_router
from app.sensors.router import router as base_sensor_router
import numpy as np

from common.shema.simulate import SimulateSchema
try:
  Base.metadata.create_all(bind=engine)
  print("Tablas creadas correctamente.")

except Exception as e:
    print(e)

app = FastAPI()
app.include_router(base_behavior_router)
app.include_router(base_sensor_router)


origins = [
    "http://localhost:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello World"}


