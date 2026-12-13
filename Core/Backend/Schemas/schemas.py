#import libraries and create global variables 
from pydantic import BaseModel ,Field , ConfigDict , field_validator
#hint: to request infos like post , put,delete we must use Costschema for send client data ofcourse to get_response  for client like get(with internal item),search , get all costs we must use Response_models like Cost Response Schema and etc,...
import re
#Base Schema
class BaseSchema(BaseModel):
    model_config=ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )
    
#CostBaseSchema

class BaseCostSchema(BaseSchema):

    product_name: str = Field(
    description="Your Product Name",
    examples=["کنسول PS5", "Apple iPhone 16"]
)
    amount:float=Field(description="Your Amount:",
                       ge=1000)


    @field_validator("product_name")
    @classmethod
    def validate_productname(cls, value: str) -> str:

        value = value.strip()


        pattern=r"^[a-zA-Z0-9\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\s\-_.()]+$"

        if not value or not value.replace(" ", "") or not re.fullmatch(pattern,value):
            raise ValueError(
                "Product Name must contain alphabetic characters"
            )

        return value








class CostResponseSchema(BaseCostSchema):
    id:int=Field(description="Your ID:")
    product_name:str=Field(description="Your Product Name:")
    amount:float=Field(description="Your Amount:")
    Authority:str=Field(description="Your Authority:")

    @field_validator("product_name")
    @classmethod
    def validate_productname(cls, value: str) -> str:

        value = value.strip()


        pattern=r"^[a-zA-Z0-9\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\s\-_.()]+$"

        if not value or not value.replace(" ", "") or not re.fullmatch(pattern,value):
            raise ValueError(
                "Product Name must contain alphabetic characters"
            )

        return value



class APIResponseSchema(BaseSchema):
    success:bool
    message:str

class CostListResponseSchema(BaseSchema):
    success:bool
    message:str
    data:list[CostResponseSchema]



