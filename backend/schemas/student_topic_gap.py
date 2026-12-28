
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class StudentTopicGapCreate(BaseModel):
    student_id: int
    topic_id: int
    assessment_id: int | None = None
    confidence_score: Decimal | None = Field(
        default=None, ge=0, le=100
    )
    evidence_count: int | None = Field(default=1, ge=0)
    gap_status: str | None = "identified"


class StudentTopicGapUpdate(BaseModel):
    assessment_id: int | None = None
    confidence_score: Decimal | None = Field(
        default=None, ge=0, le=100
    )
    evidence_count: int | None = Field(default=None, ge=0)
    gap_status: str | None = None


class StudentTopicGapResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    gap_id: int
    student_id: int
    topic_id: int
    assessment_id: int | None
    confidence_score: Decimal | None
    evidence_count: int | None
    gap_status: str | None
    detected_at: datetime | None
