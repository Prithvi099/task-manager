from fastapi import APIRouter , HTTPException , status
from requests import session
from backend.services import tasks as tasks_service
from backend.dependencies import SessionDep
from backend.models import Task 
from backend.schemas import TaskCreate , TaskRead , TaskUpdate
from sqlmodel import select
from typing import List
router=APIRouter(prefix="/tasks",tags=["tasks"])

@router.post("",response_model=TaskRead,status_code=status.HTTP_201_CREATED)
def create_task(data:TaskCreate,session:SessionDep):
    return tasks_service.create_task(data, session)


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
    return tasks_service.update_task(data,task_id,session)
  
    
@router.delete("/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,session:SessionDep):
    return tasks_service.delete_task(task_id,session)

@router.get("",response_model=List[TaskRead],status_code=status.HTTP_200_OK)
def list_tasks(session:SessionDep):
    return tasks_service.list_tasks(session)



