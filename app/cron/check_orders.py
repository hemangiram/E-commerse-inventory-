from datetime import datetime, timedelta, timezone

from app.database.database import SessionLocal
from app.models.order import Order
from app.task.email_task import send_welcome_email





def check_orders():

    db = SessionLocal()

    try:
        five_minutes_ago = (
            datetime.now(timezone.utc) - timedelta(minutes=5)
        )

        print(f"Checking orders before: {five_minutes_ago}")

        orders = (
            db.query(Order)
            .filter(
                Order.created_at <= five_minutes_ago,
                Order.email_sent == False
            )
            .all()
        )

        print(f"Found {len(orders)} orders")

        for order in orders:

            print(f"Queue email for order: {order.id}")

            # Send task to Celery
            send_welcome_email.delay(order.id)

            # Mark as sent/queued
            order.email_sent = True

        db.commit()

    except Exception as e:

        db.rollback()
        print(f"Error: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    check_orders()