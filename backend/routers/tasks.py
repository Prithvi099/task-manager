from fastapi import APIRouter,status,Query
from requests import session
from backend.services import tasks as tasks_service
from backend.dependencies import SessionDep
from backend.models import Task 
from backend.schemas import TaskCreate , TaskRead , TaskUpdate
from sqlmodel import select
from typing import List
router=APIRouter(prefix="/tasks",tags=["tasks"])
from backend.config import settings

@router.post("",response_model=TaskRead,status_code=status.HTTP_201_CREATED)
def create_task(data:TaskCreate,session:SessionDep):
    return tasks_service.create_task(data, session)


@router.get("/{task_id}",response_model=TaskRead,status_code=status.HTTP_200_OK)
def get_task(task_id:int,session:SessionDep):
    return tasks_service.get_task(task_id,session)


@router.patch("/{task_id}",response_model=TaskRead,status_code=status.HTTP_200_OK)
def update_task(task_id:int,session:SessionDep,data:TaskUpdate):
    return tasks_service.update_task(data,task_id,session)
  
    
@router.delete("/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,session:SessionDep):
    return tasks_service.delete_task(task_id,session)

@router.get("",response_model=List[TaskRead],status_code=status.HTTP_200_OK)
def list_tasks(session:session ,
 completed: bool | None = None,
 priority: int | None = Query(None , ge=1 , le=5),
 search: str | None = None,
 offset: int = Query(0 , ge=0),
 limit: int = Query(10,ge=1,le=settings.MAX_PAGE_SIZE),
 sort_desc: bool = True ):
    return tasks_service.list_tasks(
        session=session,
        completed=completed,
        priority=priority,
        search=search,
        offset=offset,
        limit=limit,
        sort_desc=sort_desc
    )


