# class Product:
#     def __init__(self,name:str,price:float): #strongly typed
#         self.name = name
#         self.price = price
        
# p = Product("Laptop","Hello")

# print(p.price)        

# from pydantic import BaseModel,Field

# class Product(BaseModel):
#     id:int
#     name:str
#     price:float = Field(strict=True)
    
# p = Product(id=1,name="Laptop",price="65000")

# print(p.price) 
# print(type(p.price)) 

# from pydantic import BaseModel, ConfigDict

# class Product(BaseModel):
#     model_config = ConfigDict(strict=True)

#     id: int
#     name: str
#     price: float

# p = Product(id=1, name=123, price=65000)
# print(p)

# from pydantic import BaseModel,Field,ValidationError

# class Product(BaseModel):
#     id:int = Field(gt=0)
#     name:str  =Field(min_length=3,max_length=50)
#     price:float = Field(gt=0)
#     stock:int=Field(ge=0,le=1000)
 
# try:
        
#    p = Product(id=1,name="Laptop",price=500,stock=2000)

# except ValidationError as e:
#     for error in e.errors():
#         print(error['loc'],error['msg'])   

# from pydantic import BaseModel,field_validator

# class Product(BaseModel):
#     name:str
#     category:str  
    
#     @field_validator("category")
#     @classmethod
#     def validate_category(cls,value):
#         allowed = ["electronics",'furniture','clothing']
        
#         if value not in allowed:
#             raise ValueError("Invalid product category")
        
#         return value
    
# p = Product(name="Laptop",category="electronics")

# p = Product(name="Laptop",category="other") 

# print(p)   

from pydantic import BaseModel, Field, model_validator

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    discount: float = Field(ge=0)

    @model_validator(mode="after")
    def validate_discount(self):
        if self.discount > self.price:
            raise ValueError("Discount cannot exceed price")

        return self

p = Product(
    name="Laptop",
    price=50000,
    discount=60000
)
 