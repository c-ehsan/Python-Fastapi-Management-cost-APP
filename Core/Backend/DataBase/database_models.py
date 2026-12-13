from sqlalchemy import Column,Integer,String,Float
from .database import Base ,BuildDataBase


BuildDataBase.db("MydataBase")
database=BuildDataBase()



#Create CostModel
class CostModel(Base):
    __tablename__="costs"
    id=Column(Integer,primary_key=True,autoincrement=True)
    amount=Column(Float)
    product_name=Column(String,nullable=False)
    Authority=Column(String,nullable=False)


Base.metadata.create_all(bind=database.engine)