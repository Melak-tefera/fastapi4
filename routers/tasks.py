from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.task_model import Task
from models.user_model import User
from schemas.task_schema import TaskCreate, TaskUpdate, TaskResponse
from services.auth_getway import get_current_user




router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/", response_model=TaskResponse)
def create_task(data:TaskCreate, db: Session=Depends(get_db), current_user:User=Depends(get_current_user)):
    
    task= Task(title=data.title, description= data.description,  onwer_id=current_user.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task




@router.get("/", response_model=list[TaskResponse])
def get_tasks(db: Session=Depends(get_db), current_user: User=Depends(get_current_user)):
    
    tasks= db.query(Task).filter(Task.onwer_id==current_user.id).all()
    return tasks


@router.get("/page")
def get_page_by_page(page: int = Query(1, ge=1),limit: int = Query(10, ge=1, le=100), db: Session=Depends(get_db), current_user:User=Depends(get_current_user)):
    if page<1 or limit<1 or limit>100:
        raise HTTPException(status_code=400, detail="invalid pagination")
    offset= (page-1)*limit
    tasks = db.query(Task).filter(Task.onwer_id == current_user.id).order_by(Task.id.desc()).offset(offset).limit(limit).all()
    return tasks




@router.get("/search", response_model=list[TaskResponse])
def search_by_title(keyword:str="",page: int = Query(1, ge=1),limit: int = Query(10, ge=1, le=100), db: Session=Depends(get_db), current_user:User=Depends(get_current_user)):
    if page<1 or limit<1 or limit>100:
        raise HTTPException(status_code=400, detail="invalid pagination")
    
    offset= (page-1)*limit
    
    task_owner = db.query(Task).filter(Task.onwer_id == current_user.id)
    
    if keyword:
        query=task_owner.filter(Task.title.ilike(f"%{keyword}%"))
    
    tasks = query.order_by(Task.id.desc()).offset(offset).limit(limit).all()
    return tasks




@router.get("/{task_id}",response_model=TaskResponse)
def get_task_by_id( task_id:int,db:Session=Depends(get_db), current_user:User=Depends(get_current_user)):
    
    task=db.query(Task).filter(Task.id==task_id, Task.onwer_id==current_user.id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="task not found")
    return task



@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id:int, data:TaskUpdate, db:Session=Depends(get_db), current_user:User=Depends(get_current_user)):
    
    task=db.query(Task).filter(Task.id==task_id, Task.onwer_id==current_user.id).first()
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    update_data= data.model_dump(exclude_unset=True) #Converts the Pydantic object into a Python dictionary containing only fields the client actually provided
    for key, value in update_data.items():#This changes an object's attribute dynamically. like (task, "complete","true")
        setattr(task,key,value)
    db.commit()
    db.refresh(task)
    return task

@router.delete("/{task_id}")
def delete_task(task_id: int,db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id,Task.onwer_id == current_user.id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()
    return {
        "message:":"Task deleted successfully"
    }
    

