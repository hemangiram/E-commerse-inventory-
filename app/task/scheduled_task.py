from app.task.celery_app import celery




@celery.task
def daily_email_task():
    print("Daily email task is running...")
    
    return "Daily email task send"


