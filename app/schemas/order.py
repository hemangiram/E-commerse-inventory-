from pydantic import BaseModel, Field, EmailStr
from typing import List
from enum import Enum




class OrderStatus(str, Enum):
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"



class OrderItemCreate(BaseModel):
    sku: str
    quantity: int = Field(..., gt=0)



class OrderCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    customer_phone: str

    address_line1: str
    address_line2: str | None = None
    city: str
    state: str
    postal_code: str
    country: str
    items: List[OrderItemCreate]



class OrderItemResponse(BaseModel):
    sku: str
    quantity: int
    price: float


    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    customer_name: str
    customer_email: EmailStr
    customer_phone: str
    address_line1: str
    address_line2: str | None = None
    city: str
    state: str 
    postal_code: str
    country: str
    status: OrderStatus
    

    subtotal: float
    discount: float
    final_total: float

    items: List[OrderItemResponse]
    

    class Config:
        from_attributes = True