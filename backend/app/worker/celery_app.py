from celery import Celery

celery_app = Celery(
    "rfp_worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)

celery_app.conf.update(
    broker_url="redis://localhost:6379/0",
    result_backend="redis://localhost:6379/0",
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    # --- Fixes for Redis task accumulation & avoiding manual purge ---
    task_acks_late=False,              # Mark task acknowledged immediately upon delivery so dead state won't resurrect
    task_reject_on_worker_lost=False,  # Never re-queue tasks if a worker exits abruptly
    worker_prefetch_multiplier=1,      # Fetch only 1 message at a time; avoids greedy hoarding of tasks
    result_expires=3600,               # Expire completed task records after 1 hour to keep Redis clean
)

# Auto-discover tasks in the worker module
celery_app.autodiscover_tasks(["app.worker.tasks"])