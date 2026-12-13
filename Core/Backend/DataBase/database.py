#import libraries and create global variables 
from sqlalchemy.orm import session , sessionmaker 
from sqlalchemy import create_engine 
from sqlalchemy.orm import DeclarativeBase

#build Base

class Base(DeclarativeBase):
    pass

class BuildDataBase:
    SQLALCHEMY_DATABASE_URL:str=""
    @classmethod
    def db(cls,db_url:str):
        cls.SQLALCHEMY_DATABASE_URL=f"sqlite:///./{db_url}.db"

    def __init__(self):
        self.engine=create_engine(self.SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread": False})

        self.SessionLocal=sessionmaker(bind=self.engine,autoflush=False,autocommit=False)

    def get_db(self):
        db=self.SessionLocal()
        try:
            yield db 


        finally:
            db.close()



