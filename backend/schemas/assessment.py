
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class AssessmentCreate(BaseModel):
    offering_id: int
    created_by: int
    assessment_title: str
    assessment_type: str
    total_marks: Decimal = Field(gt=0)
    duration_minutes: int | None = Field(default=None, gt=0)


class AssessmentUpdate(BaseModel):
    assessment_title: str | None = None
    assessment_type: str | None = None
    total_marks: Decimal | None = Field(default=None, gt=0)
    duration_minutes: int | None = Field(default=None, gt=0)
    assessment_status: str | None = None


class AssessmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    assessment_id: int
    offering_id: int
    created_by: int
    assessment_title: str
    assessment_type: str
    total_marks: Decimal
    duration_minutes: int | None
    assessment_status: str | None
    created_at: datetime | None
