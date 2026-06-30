"""Sağlık kontrolü uç noktaları — CI/CD readiness/liveness probe'ları için."""
from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    """Liveness probe."""
    return {"status": "ok", "environment": settings.ENVIRONMENT}


@router.get("/ready")
def ready() -> dict:
    """Readiness probe."""
    return {"status": "ready"}
