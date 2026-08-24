# from datetime import datetime

# from app.task.celery_app import celery




# @celery.task(name="app.task.scheduled_task.test_beat")
# def test_beat():
#     now = datetime.now()

#     print("=" * 50)
#     print(f"CELERY BEAT TASK EXECUTED: {now}")
#     print("=" * 50)

#     with open("beat_test.log", "a") as file:
#         file.write(f"Beat executed at: {now}\n")