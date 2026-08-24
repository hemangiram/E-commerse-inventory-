import os
from celery import Celery





broker_url = os.getenv(
    "CELERY_BROKER_URL",
    "redis://localhost:6379/0"
)

result_backend = os.getenv(
    "CELERY_RESULT_BACKEND",
    "redis://localhost:6379/0"
)



celery = Celery(
    "inventory",
    broker=broker_url,
    backend=result_backend,
    # include=[
    #         "app.task.scheduled_task",
    #     ],
)


# celery.conf.beat_schedule = {
#     "test-every-minutes":{
#         "task": "app.task.scheduled_task.test_beat",
#         "schedule": 60.0,
#     },
# }


celery.conf.imports = (
    "app.task.order_task",

)



