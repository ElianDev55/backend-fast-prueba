from fastapi import APIRouter
from app.behaviors.service import BehaviorService
from app.behaviors.shema import BehaviorSchema, BehaviorUpdateSchema
from app.config.databse import sessionLocal

router = APIRouter( prefix="/behaviors", tags=["behaviors"])
behavior_service = BehaviorService(sessionLocal())

@router.post("/")
def create_behavior(behavior: BehaviorSchema):
    return behavior_service.create_behavior(behavior)

@router.get("/")
def get_behaviors():
    return behavior_service.get_behaviors()

@router.get("/{id}")
def get_behavior_by_id(id: int):
    return behavior_service.get_by_id(id)

@router.patch("/{id}")
def update_behavior(id: int, behavior: BehaviorUpdateSchema):
    return behavior_service.update_behavior(id, behavior)

@router.delete("/{id}")
def delete_soft_behavior(id: int):
    return behavior_service.delete_soft_behavior(id)
