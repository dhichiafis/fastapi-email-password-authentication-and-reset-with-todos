from fastapi import FastAPI
from routes.todos import *
from routes.users import *
from database import *
import uvicorn 
from starlette.middleware.sessions import SessionMiddleware

from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)
app=FastAPI()
app.add_middleware(SessionMiddleware, secret_key="YOUR_RANDOM_SECRET_KEY")
app.add_middleware(
    CORSMiddleware,
    allow_headers=['*'],
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*']
)
app.include_router(users_router)
app.include_router(todo_router)

#app.include_router(profile_router)

@app.get('/')
async def home():
    return {'message':'welcome to email and password as backend'}