
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class TeacherAssignmentCreate(BaseModel):
    teacher_id: int
    offering_id: int


class TeacherAssignmentUpdate(BaseModel):
    teacher_id: int | None = None
    offering_id: int | None = None


class TeacherAssignmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    assignment_id: int
    teacher_id: int
    offering_id: int
    assigned_at: datetime | None
