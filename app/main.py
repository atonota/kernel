"""Metawork Kernel — FastAPI uygulama giriş noktası."""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.logging import logger, setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger.info("Metawork Kernel başlatılıyor (env=%s)", settings.ENVIRONMENT)
    yield
    logger.info("Metawork Kernel kapatılıyor")


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="0.1.0",
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.include_router(api_router, prefix=settings.API_V1_PREFIX)


@app.get("/")
def root() -> dict:
    return {"service": settings.PROJECT_NAME, "version": "0.1.0"}
