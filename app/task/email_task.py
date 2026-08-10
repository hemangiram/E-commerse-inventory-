from app.task.celery_app import celery
from app.services.email_service import send_order_email


@celery.task
def send_welcome_email(order_id: int):
    print(f"Sending email for order: {order_id}")

    send_order_email(order_id)

    return f"Email sent for order {order_id}"