
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class MarksAuditLogCreate(BaseModel):
    result_id: int
    changed_by: int
    updated_marks: Decimal = Field(ge=0)
    change_reason: str


class MarksAuditLogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    audit_id: int
    result_id: int
    changed_by: int
    previous_marks: Decimal | None
    updated_marks: Decimal
    change_reason: str
    changed_at: datetime | None
