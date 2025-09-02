from sqlalchemy.orm import Session
from app.behaviors.model import BehaviorModel
from app.behaviors.shema import BehaviorSchema, BehaviorUpdateSchema


class BehaviorService:
  def __init__(self, db: Session):
    self.db = db

  def create_behavior(self, behavior: BehaviorSchema):
    try:    
      behavior = BehaviorModel(name=behavior.name)
      self.db.add(behavior)
      self.db.commit()
      self.db.refresh(behavior)
      self.db.close()
      return "Behavior created successfully"
    except Exception as e:
      print(e)
      return "Base behavior creation failed"
  
  def get_behaviors(self):      
    try:
      behaviors = self.db.query(BehaviorModel).all()
      return behaviors
    except Exception as e:
      print(e)
      return "Behavior retrieval failed"
  
  
  def get_by_id(self, id: int):
    try:
      behavior = self.db.query(BehaviorModel).filter(BehaviorModel.id == id , BehaviorModel.is_deleted == False).first()
      if not behavior:
        return "Behavior not found"
      return behavior
    except Exception as e:
      print(e)
      return "Behavior retrieval failed"
  
  def update_behavior(self, id: int, behavior: BehaviorUpdateSchema):
    try:
      behaviorIsExist = self.db.query(BehaviorModel).filter(BehaviorModel.id == id).first()
      if not behaviorIsExist:
        return "Behavior not found"
      
      behavior_dic = behavior.model_dump(exclude_unset=True)
      self.db.query(BehaviorModel).filter(BehaviorModel.id == id).update(behavior_dic)
      self.db.commit()
      self.db.refresh(behavior)
      self.db.close()
      return "Behavior updated successfully"
    except Exception as e:
      print(e)
      return "Behavior update failed"
  
  def delete_soft_behavior(self, id: int):
    try:
      behavior = self.db.query(BehaviorModel).filter(BehaviorModel.id == id).first()
      behavior.is_deleted = True
      self.db.commit()
      self.db.refresh(behavior)
      self.db.close()
      return "Behavior deleted successfully"
    except Exception as e:
      print(e)
      return "Behavior deletion failed"
