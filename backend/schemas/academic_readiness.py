
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class AcademicReadinessCreate(BaseModel):
    student_id: int
    session_id: int
    readiness_score: Decimal | None = Field(
        default=None, ge=0, le=100
    )
    readiness_status: str | None = None


class AcademicReadinessUpdate(BaseModel):
    readiness_score: Decimal | None = Field(
        default=None, ge=0, le=100
    )
    readiness_status: str | None = None


class AcademicReadinessResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    readiness_id: int
    student_id: int
    session_id: int
    readiness_score: Decimal | None
    readiness_status: str | None
    calculated_at: datetime | None
