from fastapi import FastAPI, Depends, APIRouter, status, Query
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.models.user import User
from app.core.security import get_current_user
from app.services.inventory_service import (
    create_product,
    get_products,
    get_product_by_sku,
    update_product,
    delete_product,
    get_inventory,
)
from app.core.security import required_role



router = APIRouter(
    prefix="/api/inventory",
    tags=["Inventory"]
)



@router.post("")
def create_new_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(required_role("ADMIN"))
):
    product = create_product(
        db=db,
        product_in=product
    )
    return product




@router.get("")
def list_products(
    category: str | None = Query(default=None),
    min_price: float | None = Query(default=None),
    max_price: float | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * limit

    return get_products(
        db=db,
        category=category,
        min_price=min_price,
        max_price=max_price,
        skip=skip,
        limit=limit,
    )



@router.get("/{sku}")
def get_product(
    sku: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_product_by_sku(
        db=db,
        sku=sku,
    )



@router.put("/{sku}")
def update_existing_product(
    sku:str,
    product_data:ProductUpdate,
    db:Session = Depends(get_db),
    current_user:User = Depends(required_role("ADMIN"))
):
    return update_product(
        db=db,
        sku=sku,
        product_data=product_data
    )



@router.delete("/{sku}")
def delete_existing_product(
    sku: str,
    db: Session = Depends(get_db),
    current_user:User = Depends(required_role("ADMIN"))
):
    return delete_product(
        db=db,
        sku=sku,
    )



@router.get("")
def inventory(
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_user)
):
    products = db.query(Product).all()

    return {
        "count": len(products),
        "products": products
    }



