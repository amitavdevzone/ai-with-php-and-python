import time

from app.core.celery_app import celery_app


@celery_app.task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 2},
)
def test_job(self):
    time.sleep(10)
    print("Test job started")
    return "Test job completed"
