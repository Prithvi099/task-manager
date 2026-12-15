from fastapi import APIRouter , HTTPException , status 
from sqlmodel import select 
from backend.dependencies import SessionDep
from backend.models import Task 
from backend.schemas import TaskCreate , TaskRead
router=APIRouter(prefix="/tasks",tags=["tasks"])

@router.post('/tasks',"",response_model=TaskRead,status=status.HTTP_201_CREATED)
def create_task(data:TaskCreate,session:SessionDep):
    task=Task.model_validate(data)
    
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@router.read('/read_tasks',response_model=list[TaskRead])
def get_task(task_id:int,session:SessionDep,task=Task):
    statement=select(task,task_id)
    tasks=session.exec(statement).all()
    if task is None:
        raise HTTPException(
            status=404,
            details="result not found"
        )
    return tasks
        