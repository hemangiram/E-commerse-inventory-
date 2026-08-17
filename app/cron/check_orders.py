from datetime import datetime, timedelta, timezone

from app.database.database import SessionLocal
from app.models.order import Order
from app.task.email_task import send_welcome_email





def check_orders():

    db = SessionLocal()

    try:
        before = (
            datetime.now(timezone.utc) - timedelta(minutes=5)
        )

        print(f"Checking orders before: {before}")

        orders = (
            db.query(Order)
            .filter(
                Order.created_at <= before,
                Order.email_sent == True
            )
            .all()
        )

        print(f"Found {len(orders)} orders")

        for order in orders:
            print(f"Queue email for order: {order.id}")

            # Send task to Celery
            send_welcome_email.delay(order.id)

    finally:
        db.close()


if __name__ == "__main__":
    check_orders()