from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Literal


UserRole = Literal["admin", "teacher", "student"]


class UserCreate(BaseModel):
    institution_id: int
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: Literal["teacher", "student"]
    student_id: int | None = None
    teacher_id: int | None = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
    institution_id: int
    email: EmailStr
    role: UserRole
    student_id: int | None
    teacher_id: int | None
    is_active: bool


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    is_active: bool | None = None


class UserListResponse(BaseModel):
    items: list[UserResponse] = Field(default_factory=list)
    total: int
    limit: int
    offset: int
