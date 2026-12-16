# backend/src/workers/celery_app.py
from celery import Celery
from src.config import Config

# Create Celery app
app = Celery(
    "GhostCrypter",
    broker=Config.CELERY_BROKER_URL,
    backend=Config.CELERY_RESULT_BACKEND,
)

# Celery configuration
app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    broker_connection_retry_on_startup=True,
    result_expires=3600,
    task_track_started=True,
    task_acks_late=True,
)

# Import all tasks (this registers them)
import src.workers.tasks  # noqa: E402,F401

# Export app for command-line reference
celery_app = app

print(f"✅ Celery app configured with broker: {Config.CELERY_BROKER_URL}")
