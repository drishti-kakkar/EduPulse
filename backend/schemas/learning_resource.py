
from datetime import datetime

from pydantic import BaseModel, ConfigDict, HttpUrl


class LearningResourceCreate(BaseModel):
    institution_id: int
    topic_id: int
    created_by: int
    resource_title: str
    resource_type: str
    resource_url: str


class LearningResourceUpdate(BaseModel):
    resource_title: str | None = None
    resource_type: str | None = None
    resource_url: str | None = None
    approval_status: str | None = None


class LearningResourceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    resource_id: int
    institution_id: int
    topic_id: int
    created_by: int
    resource_title: str
    resource_type: str
    resource_url: str
    approval_status: str | None
    created_at: datetime | None
