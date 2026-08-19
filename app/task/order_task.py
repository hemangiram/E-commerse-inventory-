from app.task.celery_app import celery
from app.database.database import SessionLocal
from app.models.order import Order





@celery.task(name="app.task.order_task.delete_order")
def delete_order(order_id: int):

    print("========== DELETE ORDER TASK START ==========")
    print(f"Received order_id: {order_id}")

    db = SessionLocal()

    try:
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

        print("Order query successful")

        if order is None:
            print(f"Order {order_id} not found")
            return

        print(f"Deleting order: {order.id}")

        db.delete(order)
        db.commit()

        print(f"Order {order.id} deleted successfully")

    except Exception as e:
        db.rollback()
        print(f"Error deleting order {order_id}: {e}")
        raise


    finally:
        db.close()