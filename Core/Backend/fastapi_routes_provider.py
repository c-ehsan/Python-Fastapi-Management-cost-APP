#import libraries and create global variables
from fastapi import FastAPI,status,HTTPException , Path , Query,Depends
from fastapi.responses import JSONResponse
from uuid import uuid4
from typing import Optional
from Core.Backend.Schemas.schemas  import BaseCostSchema  , CostResponseSchema, CostListResponseSchema
from Core.Backend.DataBase.database import BuildDataBase
from Core.Backend.DataBase.database_models import CostModel
from sqlalchemy.orm import session , Session
import uvicorn





class FastApiProvider:
    def __init__(self):
        self.app=FastAPI()
        self.__db=BuildDataBase().get_db


    @property
    def db_dependency(self):
        return self.__db





    def get_costs(self,db:Session):
        return db.query(CostModel).order_by(CostModel.id.desc()).all()


    



    def create_relative_routes(self):

        # GET METHODS
        #Get all costs
        @self.app.get("/costs",response_model=CostListResponseSchema)
        def get_all_costs(db:session=Depends(self.db_dependency)):
            query=db.query(CostModel).all()
            if query:
                return {
                    "success":True,
                    "message":"Costs Retrieved successfully",
                    "data":query
                }

        
            return {
                "success":False,
                "message":"Couldnt Retreived Costs",
                "data":[]
            }


        @self.app.get("/search_costs",response_model=CostListResponseSchema)
        #search cost with  a input q 
        def search_item(q:Optional[str]=Query(
                            None,
                            title="Search Method",
                            description="this endpoint just for search(filters) your products",
                            max_length=50,
                
                        ),db:session=Depends(self.db_dependency)):

                        result=db.query(CostModel).filter_by(product_name=q).all()

                        if result:
                                return{
                                    "success":True,
                                    "message":"Your choosen field Returns successfully",
                                    "data":result
                
                                }
                        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"{q} Was not found")




                



        
        #search cost with item id
        @self.app.get("/costs/{item_id}",response_model=CostResponseSchema)
        def get_cost_item_id(item_id:int=Path(title="Get Product:",description="this endpoint get id and returns infos..."),db:session=Depends(self.db_dependency)):

            item=db.query(CostModel).filter_by(id=item_id).first()
            if item:
                 return item

            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"{item_id} was not found")

         
        #post endpoint
        @self.app.post("/costs",response_model=CostResponseSchema)
        def post_new_item(cost:BaseCostSchema,db:session=Depends(self.db_dependency)):
            new_product=CostModel(product_name=cost.product_name,amount=cost.amount,Authority=str(uuid4()))
            db.add(new_product)
            db.commit()
            db.refresh(new_product)
            if new_product:
                return new_product

            raise HTTPException(status_code=status.HTTP_405_METHOD_NOT_ALLOWED,detail="Couldnt post this item")

            


        #update endpoint
        @self.app.put("/costs/{item_id}",response_model=CostResponseSchema)
        def update_item(item_id:int,cost:BaseCostSchema,db:session=Depends(self.db_dependency)):
            item=db.query(CostModel).filter_by(id=item_id).one_or_none()
            if item:
                item.product_name=cost.product_name
                item.amount=cost.amount
                db.commit()
                db.refresh(item)
                return item

            raise HTTPException(status_code=status.HTTP_405_METHOD_NOT_ALLOWED)

        #Delete endpoint
        @self.app.delete("/costs/{item_id}",response_model=CostResponseSchema)
        def delete_item(item_id:int,db:session=Depends(self.db_dependency)):
            item=db.query(CostModel).filter_by(id=item_id).one_or_none()

            if item:
                db.delete(item)
                db.commit()
                return item



            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        




    def run(self):
        uvicorn.run(app=self.app,host="0.0.0.0",port=5000)


