from celery import Celery
from celery.schedules import crontab


celery = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)


celery.conf.timezone = "Asia/Kolkata"
celery.conf.enable_utc = True



celery.conf.beat_schedule = {
    "check-orders-every-minute": {
        "task": "app.task.scheduled_task.daily_email_task",
        "schedule": 60.0,
    },
}







