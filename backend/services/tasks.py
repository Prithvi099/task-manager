from sqlmodel import Session ,select
from backend.models import Task
from backend.schemas import TaskCreate,TaskUpdate
from fastapi import HTTPException


def create_task(data:TaskCreate,session:Session):
    task=Task.model_validate(data)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task 
    
    
def update_task(data:TaskUpdate,task_id:int,session:Session):
    task=session.get(Task,task_id)
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="its not found"
        )
        
    updated_task=data.model_dump(exclude_unset=True)
    for field in "title","completed","priority" :
        if field in updated_task and updated_task[field] is None:
            raise HTTPException(
                status_code=422,
                detail="field not found"
            )
    task.sqlmodel_update(updated_task)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
    
def delete_task(task_id:int,session:Session):
    task=session.get(Task,task_id)
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="task not found"
        )
    session.delete(task)
    session.commit()
    
def list_tasks(session:Session,completed:bool|None=None,priority:int|None=None,search:str|None=None,offset:int=0,limit:int=10,sort_desc:bool=True):
    statement=select(Task)
    if completed is not None:
        statement=statement.where(Task.completed == completed)
    
    if priority is not None:
        statement=statement.where(Task.priority == priority)
        
    if search:
        statement=statement.where(Task.title.contains(search , autoescape=True))
    
    if sort_desc is not None :
        statement=statement.order_by(Task.created_at.sort_desc() , Task.id.sort_desc())
    else:
        statement=statement.order_by(Task.created_at.sort_aesc() , Task.id.sort_aesc())
        
    statement=statement.where(Task.offset(offset).limit(limit))
    
    return session.exec(statement).all()


def get_task(task_id:int,session:Session):
    tasks=session.get(Task,task_id)
    if tasks is None:
            raise HTTPException(
                status_code=404,
                detail="result not found"
            )
    return tasks
