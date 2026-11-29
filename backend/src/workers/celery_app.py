# from celery import Celery
# from src.config import Config

# app = Celery(
#     "tasks",
#     broker=Config.REDIS_URL,
#     backend=Config.REDIS_URL
# )

# app.conf.update(
#     task_serializer="json",
#     accept_content=["json"],
#     result_serializer="json",
#     timezone="UTC",
#     enable_utc=True
# )


from celery import Celery
from src.config import Config

app = Celery(
    "tasks",
    broker=Config.REDIS_URL,
    backend=Config.REDIS_URL,
)

app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

celery_app = app

import src.workers.tasks  # noqa: E402,F401