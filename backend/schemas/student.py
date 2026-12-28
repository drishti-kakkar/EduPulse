
from pydantic import BaseModel, ConfigDict, EmailStr


class StudentCreate(BaseModel):
    institution_id: int
    student_code: str
    first_name: str
    last_name: str | None = None
    email: EmailStr | None = None


class StudentUpdate(BaseModel):
    student_code: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    is_active: bool | None = None


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    student_id: int
    institution_id: int
    student_code: str
    first_name: str
    last_name: str | None
    email: EmailStr | None
    is_active: bool | None
