import asyncio
from app.task.celery_app import celery
from app.database.database import SessionLocal
from app.models.order import Order
from app.services.email_service import send_order_email





@celery.task(name="app.task.email_task.send_welcome_email")
def send_welcome_email(order_id: int):

    print("========== CELERY TASK START ==========")
    print(f"Received order_id: {order_id}")

    db = SessionLocal()

    try:
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

        if not order:
            print(f"Order {order_id} not found")
            return

        print(f"Order found: {order.id}")
        print(f"Customer email: {order.customer_email}")

        asyncio.run(
            send_order_email(
                order.customer_email,
                order
            )
        )

        order.email_sent = True
        db.commit()

        print(f"Email sent for order: {order_id}")
        print("email_sent = True")

    except Exception as e:
        db.rollback()
        print(f"Email task failed: {e}")
        raise

    finally:
        db.close()

        print("========== CELERY TASK END ==========")