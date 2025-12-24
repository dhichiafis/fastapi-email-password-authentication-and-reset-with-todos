from sqlalchemy import create_engine

from sqlalchemy.orm import Session,sessionmaker,declarative_base

Base=declarative_base()


db_url="sqlite:///second1.db"

engine=create_engine(db_url)

SessionFactory=sessionmaker(bind=engine,autoflush=False,autocommit=False)


def connect():
    db=SessionFactory()
    try:
        yield db 
    finally:
        db.close()