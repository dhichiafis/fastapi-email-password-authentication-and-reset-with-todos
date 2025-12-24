from fastapi import APIRouter,Depends,status

from models.model import *
from models.schemas import *
from database import *
from security import *

todo_router=APIRouter(prefix='/todos',tags=['todos'])

@todo_router.post('/new')
async def create_todo(
    todo:TodoCreate,
    user:User=Depends(get_current_active_user),
    db:Session=Depends(connect)
):
    extodo=db.query(Todo).filter(Todo.title==todo.title).first()
    if extodo:
        raise HTTPException(
            detail='todo alread created',
            status_code=status.HTTP_403_FORBIDDEN
        )
    new_todo=Todo(title=todo.title,description=todo.description,user_id=user.id)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@todo_router.get('/all',response_model=list[TodoBase])
async def get_all_todos(
    db:Session=Depends(connect)
):
    return db.query(Todo).all()

#


@todo_router.get('/mine',response_model=list[TodoBase])
async def get_my_todos(
    user:User=Depends(get_current_active_user),
    db:Session=Depends(connect)
):
    mytodos=db.query(Todo).filter(Todo.user_id==user.id).all()
    return mytodos

@todo_router.get('/',response_model=TodoBase)
async def get_todo(id:int,db:Session=Depends(connect)):
    todo=db.query(Todo).filter(Todo.id==id).first()
    return todo