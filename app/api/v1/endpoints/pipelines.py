"""CI/CD pipeline uç noktaları — iskelet."""
from fastapi import APIRouter, status

from app.schemas.pipeline import PipelineCreate, PipelineRead

router = APIRouter(prefix="/pipelines", tags=["pipelines"])


@router.get("", response_model=list[PipelineRead])
def list_pipelines() -> list[PipelineRead]:
    """Tüm pipeline'ları listele."""
    return []


@router.post("", response_model=PipelineRead, status_code=status.HTTP_201_CREATED)
def create_pipeline(payload: PipelineCreate) -> PipelineRead:
    """Yeni bir pipeline tetikle."""
    return PipelineRead(id=1, name=payload.name, status="queued", ref=payload.ref)
