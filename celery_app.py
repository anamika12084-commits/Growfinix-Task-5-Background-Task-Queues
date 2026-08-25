from celery import Celery

celery_app = Celery(
    "growfinix_task5",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
    include=["tasks"]
)