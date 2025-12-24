from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session 
from models.model import *
from models.schemas import *
from fastapi.security import OAuth2AuthorizationCodeBearer,OAuth2PasswordRequestForm
from security import *
import os
from database import *


from fastapi import Request
from fastapi.responses import RedirectResponse
#from authlib.integrations.starlette_client import OAuth
from starlette.config import Config




users_router=APIRouter(tags=['users'],prefix='/users')


@users_router.post('/new',response_model=UserBase)
async def create_user(
    user:UserCreate,
    db:Session=Depends(connect)
):
    
    ex_user=db.query(User).filter(User.email==user.email).first()
    if ex_user:
        raise HTTPException(
            detail='user with username already exists',
            status_code=status.HTTP_401_UNAUTHORIZED
        )
    password=get_password_hash(user.password)
    new_user=User(email=user.email,fullname=user.fullname,password=password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@users_router.post('/reset/password')
async def reset_user_password(
    user:PasswordReset,
    db:Session=Depends(connect)
):
    ex_user=db.query(User).filter(User.email==user.email).first()
    if not ex_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='user with the specified user does not exist')
    
    password=get_password_hash(user.password)
    ex_user.password=password 
    db.commit()
    return {'message':'password reset successfull'}

@users_router.post("/token")
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm=Depends(),
    db:Session=Depends(connect)
) -> Token:
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")


@users_router.get("/users/me/", response_model=UserBase)
async def read_users_me(
    current_user:User=Depends(get_current_active_user),
):
    return current_user


@users_router.get('/all',response_model=list[UserBase])
async def get_all_users(db:Session=Depends(connect)):
    return db.query(User).all()


@users_router.get('/{email}')
async def get_user_by_email(email:str,db:Session=Depends(connect)):
    user=db.query(User).filter(User.email==email).first()

    return user 