from pydantic import BaseModel,EmailStr,ConfigDict

from datetime import datetime


class TodoCreate(BaseModel):
    title:str 
    description:str 


class TodoBase(TodoCreate):
    id:int 
    user_id:int 
    created_at:datetime
    model_config=ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    fullname:str 
    email:EmailStr
    password:str 

class PasswordReset(BaseModel):
    email:EmailStr
    password:str 

class UserBase(BaseModel):
    id:int 
    fullname:str
    email:EmailStr
    created_at:datetime
    
    model_config = ConfigDict(from_attributes=True)




class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: EmailStr