
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class AssessmentResultCreate(BaseModel):
    attempt_id: int
    total_marks_obtained: Decimal = Field(ge=0)


class AssessmentResultUpdate(BaseModel):
    total_marks_obtained: Decimal | None = Field(default=None, ge=0)
    evaluation_status: str | None = None
    evaluated_at: datetime | None = None


class AssessmentResultResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    result_id: int
    attempt_id: int
    total_marks_obtained: Decimal
    evaluation_status: str | None
    evaluated_at: datetime | None
