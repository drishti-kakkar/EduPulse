
from datetime import date

from pydantic import BaseModel, ConfigDict


class StudentEnrollmentCreate(BaseModel):
    student_id: int
    session_id: int
    division_id: int


class StudentEnrollmentUpdate(BaseModel):
    division_id: int | None = None
    enrollment_status: str | None = None


class StudentEnrollmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    enrollment_id: int
    student_id: int
    session_id: int
    division_id: int
    enrollment_date: date | None
    enrollment_status: str | None
