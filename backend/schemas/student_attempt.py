
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class StudentAttemptCreate(BaseModel):
    assessment_id: int
    student_id: int


class StudentAttemptUpdate(BaseModel):
    submitted_at: datetime | None = None
    attempt_status: str | None = None


class StudentAttemptResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    attempt_id: int
    assessment_id: int
    student_id: int
    started_at: datetime | None
    submitted_at: datetime | None
    attempt_status: str | None
