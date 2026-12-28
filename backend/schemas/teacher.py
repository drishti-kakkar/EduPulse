
from pydantic import BaseModel, ConfigDict, EmailStr


class TeacherCreate(BaseModel):
    institution_id: int
    employee_code: str
    first_name: str
    last_name: str | None = None
    email: EmailStr | None = None


class TeacherUpdate(BaseModel):
    employee_code: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None


class TeacherResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    teacher_id: int
    institution_id: int
    employee_code: str
    first_name: str
    last_name: str | None
    email: EmailStr | None
