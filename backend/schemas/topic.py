
from pydantic import BaseModel, ConfigDict


class TopicCreate(BaseModel):
    subject_id: int
    topic_name: str
    topic_code: str
    description: str | None = None


class TopicUpdate(BaseModel):
    topic_name: str | None = None
    topic_code: str | None = None
    description: str | None = None


class TopicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    topic_id: int
    subject_id: int
    topic_name: str
    topic_code: str
    description: str | None
