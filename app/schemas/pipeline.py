"""Pipeline Pydantic şemaları."""
from pydantic import BaseModel, ConfigDict


class PipelineBase(BaseModel):
    name: str
    ref: str = "main"


class PipelineCreate(PipelineBase):
    """Yeni pipeline tetikleme isteği."""


class PipelineRead(PipelineBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str
