"""Celery uygulaması — CI/CD job'larının asenkron çalıştırılması için."""
from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "metawork",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)


@celery_app.task(name="pipelines.run")
def run_pipeline(pipeline_id: int) -> dict:
    """Bir pipeline'ı çalıştır (iskelet)."""
    return {"pipeline_id": pipeline_id, "status": "completed"}
