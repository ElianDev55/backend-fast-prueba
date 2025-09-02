import random
from scipy import signal
from fastapi import APIRouter
from app.behaviors.service import BehaviorService
from app.sensors.service import SensorService
from app.sensors.shema import SensorSchema
from app.config.databse import sessionLocal
from common.shema.simulate import SimulateSchema
import numpy as np
router = APIRouter( prefix="/sensors", tags=["sensors"])
sensor_service = SensorService(sessionLocal())
behavior_service = BehaviorService(sessionLocal())



@router.post("/")
def create_sensor(sensor: SensorSchema):
    return sensor_service.create_sensor(sensor)

@router.get("/")
def get_sensors():
    return sensor_service.get_sensors()

@router.get("/{id}")
def get_sensor_by_id(id: int):
    return sensor_service.get_by_id(id)

@router.patch("/{id}")
def update_sensor(id: int, sensor: SensorSchema):
    return sensor_service.update_sensor(id, sensor)

@router.delete("/{id}")
def delete_soft_sensor(id: int):
    return sensor_service.delete_soft_sensor(id)

@router.get("/simulate/{ids_sensors}")
def simulate(ids_sensors: str):
    
    if not ids_sensors:
        return "Please provide a list of sensor ids"
    
    list_ids = []
    ids_sensors = ids_sensors.split(",")
    ids_sensors = list(map(int, ids_sensors))
    print(ids_sensors)
    for id in ids_sensors:
        sensor = sensor_service.get_by_id(id)
        if sensor:
            list_ids.append(sensor)
        else:
            pass
    simulates = []
    valueRandom = random.randint(1, 100)
    for sensor in list_ids:
        simulate = evaluate_wave(valueRandom, sensor.behavior_id)
        simulates.append(simulate)
    return simulates


def evaluate_wave(value: int, behavior: int) -> float:
    """
    Evalúa una función de onda periódica para valores de 1 a 100.

    Parámetros:

    value (int): número entre 1 y 100.
    function_name (str): 'sawtooth', 'square', 'triangle'.

    Retorna:
    float: valor de la función periódica.
    """
    behavior = behavior_service.get_by_id(behavior)
    if not behavior:
        raise ValueError("Behavior not found")

    function_name = behavior.name
    print(behavior)
    print(function_name)
    
    
    
    if not 1 <= value <= 100:
        raise ValueError("El valor debe estar entre 1 y 100.")

    t = value / 100 # Normalización a ciclo de onda (0 a 1)

    if function_name == "sawtooth":
        return signal.sawtooth(2 * np.pi * t)
    elif function_name == "square":
        return signal.square(2 * np.pi * t)
    elif function_name == "triangle":
        return signal.sawtooth(2 * np.pi * t, width=0.5)
    else:
        raise ValueError("Función no soportada. Usa 'sawtooth', 'square' o 'triangle'.")
