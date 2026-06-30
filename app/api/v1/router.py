"""v1 API ana yönlendiricisi — tüm uç nokta modüllerini birleştirir."""
from fastapi import APIRouter

from app.api.v1.endpoints import health, pipelines

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(pipelines.router)
