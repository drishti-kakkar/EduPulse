
from pydantic import BaseModel, ConfigDict


class DepartmentCreate(BaseModel):
    institution_id: int
    department_name: str
    department_code: str


class DepartmentUpdate(BaseModel):
    department_name: str | None = None
    department_code: str | None = None
    is_active: bool | None = None


class DepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    department_id: int
    institution_id: int
    department_name: str
    department_code: str
    is_active: bool | None
