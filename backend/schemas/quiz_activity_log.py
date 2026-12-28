
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class QuizActivityLogCreate(BaseModel):
    attempt_id: int
    event_type: str
    event_details: dict[str, Any] | None = None


class QuizActivityLogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    log_id: int
    attempt_id: int
    event_type: str
    event_timestamp: datetime | None
    event_details: dict[str, Any] | None
