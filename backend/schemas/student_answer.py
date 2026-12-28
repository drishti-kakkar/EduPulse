
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class StudentAnswerCreate(BaseModel):
    attempt_id: int
    question_id: int
    answer_text: str | None = None


class StudentAnswerUpdate(BaseModel):
    answer_text: str | None = None
    is_correct: bool | None = None
    marks_awarded: Decimal | None = Field(default=None, ge=0)


class StudentAnswerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    answer_id: int
    attempt_id: int
    question_id: int
    answer_text: str | None
    is_correct: bool | None
    marks_awarded: Decimal | None
    answered_at: datetime | None
