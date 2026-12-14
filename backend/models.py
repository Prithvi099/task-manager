from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime , timezone

class Task(SQLModel,table=True):
    id : int|None=Field(default=None,primary_key=True)
    title : str = Field(index=True,max_length=100)
    description : str|None = None
    completed : bool = False
    priority : int = 1
    created_at : datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
    