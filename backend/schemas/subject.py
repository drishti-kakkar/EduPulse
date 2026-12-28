
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class SubjectCreate(BaseModel):
    institution_id: int
    subject_name: str
    subject_code: str
    credits: Decimal | None = Field(default=None, ge=0)


class SubjectUpdate(BaseModel):
    subject_name: str | None = None
    subject_code: str | None = None
    credits: Decimal | None = Field(default=None, ge=0)
    is_active: bool | None = None


class SubjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    subject_id: int
    institution_id: int
    subject_name: str
    subject_code: str
    credits: Decimal | None
    is_active: bool | None
