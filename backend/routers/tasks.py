from fastapi import APIRouter , HTTPException , status
from backend.dependencies import SessionDep
from backend.models import Task 
from backend.schemas import TaskCreate , TaskRead , TaskUpdate
from sqlmodel import select
from typing import List
router=APIRouter(prefix="/tasks",tags=["tasks"])

@router.post("",response_model=TaskRead,status_code=status.HTTP_201_CREATED)
def create_task(data:TaskCreate,session:SessionDep):
    task=Task.model_validate(data)
    
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@router.get("/{task_id}",response_model=TaskRead,status_code=status.HTTP_200_OK)
def get_task(task_id:int,session:SessionDep):
    tasks=session.get(Task,task_id)
    if tasks is None:
        raise HTTPException(
            status_code=404,
            detail="result not found"
        )
    return tasks


@router.patch("/{task_id}",response_model=TaskRead,status_code=status.HTTP_201_CREATED)
def update_task(task_id:int,session:SessionDep,data:TaskUpdate):
    task=session.get(Task,task_id)
    if task is None:
        raise HTTPException(
            status_code=404,
            detail=f"{field} not found"
        )
    updated_data=data.model_dump(exclude_unset=True)
    for field in ("priority" , "completed" , "title"):
        if field in updated_data and updated_data[field] is None :
            raise HTTPException(
            status_code=422,
            detail="field not found"
        )
    task.sqlmodel_update(updated_data)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
    
@router.delete("/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,session:SessionDep):
    task=session.get(Task,task_id)
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="task not found"
        )
    session.delete(task)
    session.commit()
    return "task deleted"

@router.get("",response_model=List[TaskRead],status_code=status.HTTP_200_OK)
def list_tasks(session:SessionDep):
    all_tasks=session.exec(select(Task)).all()
    return all_tasks
