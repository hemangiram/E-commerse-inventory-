from pydantic import BaseModel, ConfigDict, Field



class ProductCreate(BaseModel):
    sku:str
    name:str
    category:str
    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)




class ProductUpdate(BaseModel):
    name:str 
    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)



class ProductResponse(BaseModel):
    sku: str
    name: str
    category: str
    price: float
    stock_quantity: int

    model_config = ConfigDict(from_attributes=True)
    