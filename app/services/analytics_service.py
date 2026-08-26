from sqlalchemy import func
from app.models.product import Product
from sqlalchemy.orm import Session





def inventory_summary(db):
    # Total inventory value
    total_inventory_value =(
        db.query(
            func.sum(
                Product.price * Product.stock_quantity
            )
        )
        .scalar()
        or 0
    )
    # TOP 3 category by total stock
    top_categories = (
        db.query(
            Product.category,
            func.sum(Product.stock_quantity).label("total_stock")
        )
        .group_by(Product.category)
        .order_by (
            func.sum(Product.stock_quantity).desc()
        )
        .limit(3)
        .all()
    )

    # Low stock price
    low_stock_products = (
        db.query(Product)
        .filter(Product.stock_quantity < 5)
        .all()
    )

    return {
        "total_inventory_value":total_inventory_value,
        "top_categories":[
            {
                "category": category,
                "total_stock":total_stock
            }
            for category, total_stock in top_categories
        ],
        "low_stock_alerts":[
            {
                "sku":product.sku,
                "name":product.name,
                "category":product.category,
                "stock_quantity":product.stock_quantity,
                "price":product.price
            }
            for product in low_stock_products
        ]
    }

