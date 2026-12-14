from pydantic import BaseModel,ConfigDict,Field
from datetime import datetime,timezone

class TaskCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title : str = Field(min_length=1,max_length=100)
    description : str|None = None
    priority : int = Field(default=1,ge=1,le=5)
    
class TaskUpdate(BaseModel):
    title : str|None = Field(default=None,min_length=1,max_length=100)
    description : str|None = None
    completed : bool|None = None
    priority : int|None = Field(default=None,ge=1,le=5)
    
class TaskRead(BaseModel):
    id : int 
    title : str
    description : str|None = None
    completed : bool
    priority : int
    created_at : datetime
    
    