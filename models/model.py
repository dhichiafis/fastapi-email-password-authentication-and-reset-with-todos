from sqlalchemy import Column,String,Integer,ForeignKey,DateTime
from sqlalchemy.orm import relationship

from database import *

from datetime import datetime


class User(Base):
    __tablename__='users'
    id=Column('id',Integer,primary_key=True)
    fullname=Column('fullname',String)
    email=Column('email',String,unique=True)
    password=Column('password',String)
    created_at=Column('created_at',DateTime,default=datetime.now)
    todos=relationship('Todo',back_populates='user')


class Todo(Base):
    __tablename__='todos'
    id=Column('id',Integer,primary_key=True)
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    title=Column('title',String,unique=True)
    description=Column('description',String)
    created_at=Column('created_at',DateTime,default=datetime.now)

    user=relationship('User',back_populates='todos')