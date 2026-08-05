from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate





def create_product(db: Session, product_in: ProductCreate):
    # 1. Check duplicate SKU
    existing_product = db.query(Product).filter(Product.sku == product_in.sku).first()
    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"A product with SKU '{product_in.sku}' already exists."
        )
    
    # 2. Create model instance
    db_product = Product(
    sku=product_in.sku,
    name=product_in.name,
    category=product_in.category,
    price=product_in.price,
    stock_quantity=product_in.stock_quantity,
)
    
    # 3. Save (Add to session)
    db.add(db_product)
    
    try:
        
        # 4. Commit transaction to database
        db.commit()
    except Exception as e:
        db.rollback()
        print(e, "**")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while saving the product."
        ) from e
    
    # 5. Refresh instance to load DB-generated fields (like IDs, timestamps)
    db.refresh(db_product)
    
    # 6. Return product or generated success/suggestion code
    return db_product




def get_products(
    db: Session,
    category: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    skip: int = 0,
    limit: int = 10,
):
    # Build query
    query = db.query(Product)

    # Apply filters
    if category:
        query = query.filter(Product.category == category)

    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    # Apply pagination
    query = query.offset(skip).limit(limit)

    # Return list
    return query.all()




def get_product_by_sku(db: Session, sku: str):
    # serch by sku
    product = db.query(Product).filter(Product.sku == sku).first()

    # Return 404 if not found
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with SKU '{sku}' not available"
        )
    # Return product
    return product




def update_product(db: Session, sku: str, product_data: ProductUpdate):
    # Find product
    product = db.query(Product).filter(Product.sku == sku).first()

    # Check if product exists
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with SKU '{sku}' not found"
        )
    # Update fields
    if product_data.name is not None:
            product.name = product_data.name

    if product_data.price is not None:
        product.price = product_data.price

    if product_data.stock_quantity is not None:
        product.stock_quantity = product_data.stock_quantity

    # Commit changes
    db.commit()

    # Refresh object
    db.refresh(product)

    # Return updated product
    return product




def delete_product(db: Session, sku: str):
    # Find product
    product = db.query(Product).filter(Product.sku == sku).first()

    # Check if product exists
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with SKU '{sku}' not possible"
        )
    
    # Delete product
    db.delete(product)

    # Commit transaction
    db.commit()

    # Return success message
    return {
        "message": "Product deleted successfully"
    }




def get_inventory(db: Session):
    products = db.query(Product).all()

    return {
        "count": len(products),
        "products": products
    }



