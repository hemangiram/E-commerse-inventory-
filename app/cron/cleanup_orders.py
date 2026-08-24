from datetime import datetime, timedelta, timezone

from app.database.database import SessionLocal
from app.models.order import Order
from app.task.order_task import delete_order




def cleanup_orders():

    db = SessionLocal()

    try:
        cutoff_time = (
            datetime.now(timezone.utc)
            - timedelta(minutes=2)
        )

        print(f"Checking orders older than 11 Am to data cleanup: {cutoff_time}")

        order = (
            db.query(Order)
            .filter(Order.created_at <= cutoff_time)
            .order_by(Order.id.asc())
            .first()
        )

        if not order:
            print("No old order found")
            return


        print(f"Queue delete task for order: {order.id}")

        delete_order.delay(order.id)

    except Exception as e:
        print(f"Cleanup error: {e}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    cleanup_orders()