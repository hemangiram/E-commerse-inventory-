from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate
from app.models.user import User
from app.task.email_task import send_welcome_email



DISCOUNT_LIMIT = 150
DISCOUNT_RATE = 0.10



def create_order(
    db: Session,
    order_data: OrderCreate,
    current_user:User
):
    """
    Create customer order.
    Steps:
    1. Validate products
    2. Validate stocks
    3. Calculate price
    4. Apply discount
    5. Create order
    6. Reduce inventory
    """

    try:
        # Step 1: Get products and validate SKU
        products = get_products(
            db,
            order_data
        )
        print(products, "&&")

        # Step 2: Validate stock
        validate_stock(
            products,
            order_data
        )

        # Step 3: Calculate subtotal
        subtotal = calculate_subtotal(
            products
        )

        # Step 4: Calculate discount
        discount = calculate_discount(
            subtotal
        )

        final_total = subtotal - discount
        
        # Step 5: Create order
        order = Order(
            customer_name=order_data.customer_name,
            customer_email = order_data.customer_email,
            customer_phone = order_data.customer_phone,
            address_line1 = order_data.address_line1,
            address_line2 = order_data.address_line2,
            city = order_data.city,
            state = order_data.state,
            postal_code = order_data.postal_code,
            country = order_data.country,
            status="PENDING",
            subtotal=subtotal,
            discount=discount,
            final_total=final_total
        )

        db.add(order)
        db.flush()

        # Step 6: Create items and reduce stock
        for product, item in products:
            order_item = OrderItem(
                order_id=order.id,
                sku=product.sku,
                quantity=item.quantity,
                price=product.price
            )

        db.add(order_item)
        # reduce inventory
        product.stock_quantity -= item.quantity

        db.commit()

        db.refresh(order_item)
        send_welcome_email.apply_async(
           args=[order.id],
           countdown= 60 * 2
           )
        
        print(send_welcome_email,order.id, "******************")

        return order

    except Exception as error:
        db.rollback()
        raise error



# Get Products
def get_products(
    db: Session,
    order_data: OrderCreate
):
    products = []
    for item in order_data.items:
        product = (
            db.query(Product)
            .filter(
                Product.sku == item.sku
            )
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=400,
                detail=f"Product {item.sku} not found"
            )
        
        products.append(
            (product, item)
        )

    return products




# Validation stock
def validate_stock(
    products,
    order_data,
):
    for product, item in products:
        if product.stock_quantity < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Insufficient stock for {product.sku}. "
                    f"Available: {product.stock_quantity}, "
                    f"Requested: {item.quantity}"
                )
            )



# Calculate Subtotal
def calculate_subtotal(products):
    subtotal = 0
    for product, item in products:
        subtotal += (
            product.price *
            item.quantity
        )
    return subtotal



# Discount Logic
def calculate_discount(subtotal):
    if subtotal > DISCOUNT_LIMIT:
        return subtotal * DISCOUNT_RATE
    return 0



# get order
def get_order(
    db: Session,
    order_id: int
):
    order = (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )
    return order



# Cancel Order
def cancel_order(
    db: Session,
    order_id: int
):
    # 1. Find order
    order = (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    # 2. Check status
    if order.status == "CANCELLED":
        raise HTTPException(
            status_code=400,
            detail="Order already cancelled"
        )
    # 3. Restore stock
    for item in order.items:
        product = (
            db.query(Product)
            .filter(
                Product.sku == item.sku
            )
            .first()
        )
        if product:
            product.stock_quantity += item.quantity

    # 4. Update order status
    order.status = "CANCELLED"

    # 5. Save
    db.commit()
    db.refresh(order)
    send_welcome_email.delay(order_id)
    print("send order cancel:", send_welcome_email)

 
    return order




def get_inventory(db: Session):
    orders = db.query(Order).all()

    return {
        "count": len(orders),
        "products": orders
    }

