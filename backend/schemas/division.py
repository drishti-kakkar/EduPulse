
from pydantic import BaseModel, ConfigDict


class DivisionCreate(BaseModel):
    semester_id: int
    division_name: str
    division_code: str


class DivisionUpdate(BaseModel):
    division_name: str | None = None
    division_code: str | None = None
    is_active: bool | None = None


class DivisionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    division_id: int
    semester_id: int
    division_name: str
    division_code: str
    is_active: bool | None
