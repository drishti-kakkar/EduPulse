
from pydantic import BaseModel, ConfigDict


class SubjectOfferingCreate(BaseModel):
    subject_id: int
    division_id: int
    session_id: int


class SubjectOfferingUpdate(BaseModel):
    subject_id: int | None = None
    division_id: int | None = None
    session_id: int | None = None


class SubjectOfferingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    offering_id: int
    subject_id: int
    division_id: int
    session_id: int
