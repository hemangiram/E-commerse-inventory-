from app.task.celery_app import celery
from app.database.database import SessionLocal
from app.models.order import Order
from app.services.email_service import send_order_email





@celery.task(
    name="app.task.email_task.send_welcome_email"
)
def send_welcome_email(order_id: int):

    db = SessionLocal()

    try:
        # Get order from database
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

        if not order:
            print(f"Order {order_id} not found")
            return

        print(f"Sending email for order: {order_id}")

        # Send email
        send_order_email(order)

        # IMPORTANT:
        # Only mark TRUE after email succeeds
        order.email_sent = True

        db.commit()
        db.refresh(order)

        print(f"Email sent and database updated for order: {order_id}")

    except Exception as e:
        db.rollback()

        print(f"Email failed for order {order_id}: {e}")

        raise

    finally:
        db.close()