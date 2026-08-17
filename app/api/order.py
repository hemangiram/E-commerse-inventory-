from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.schemas.order import (
    OrderCreate,
    OrderResponse
)
from app.services.order_service import (
    create_order,
    get_order,
    cancel_order,
    calculate_discount
)
from app.services.email_service import send_order_email, send_order_cancel_email
from fastapi import BackgroundTasks
from app.core.security import get_current_user
from app.models.user import User
from app.models.order import Order

router = APIRouter(
    prefix="/api/orders",
    tags=["Orders"]
)


# Create New Order
@router.post(
    "",
    response_model=OrderResponse,
    status_code=201
)
def place_order(
    order_data: OrderCreate,
    backgroundtask:BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    import inspect

    print(create_order)
    print(inspect.signature(create_order))
    print(create_order.__module__)

    order = create_order(
        db=db,
        order_data=order_data,
        current_user=current_user,
    )

    backgroundtask.add_task(
        send_order_email,
        order.customer_email,
        order
    )

    return order



# GET /api/orders/{order_id}
# Get Order Details
@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_order_details(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = get_order(
        db,
        order_id
    )
    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    return order


# POST /api/orders/{order_id}/cancel
# Cancel Order
@router.post(
    "/{order_id}/cancel",
    response_model=OrderResponse
)
def cancel_existing_order(
    order_id: int,
    background_tasks:BackgroundTasks,
    db: Session = Depends(get_db)
):
    order = cancel_order(
        db,
        order_id
    )
    background_tasks.add_task(
        send_order_cancel_email,
        customer_email=order.customer_email,
        order_id=order.id,
    )
 
    return order




@router.get("")
def order_get(
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_user)
):
    orders = db.query(Order).all()

    return {
        "count": len(orders),
        "products": orders
    }