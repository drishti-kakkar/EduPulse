
from pydantic import BaseModel, ConfigDict, Field


class SemesterCreate(BaseModel):
    academic_year_id: int
    semester_number: int = Field(gt=0)
    semester_name: str


class SemesterUpdate(BaseModel):
    semester_number: int | None = Field(default=None, gt=0)
    semester_name: str | None = None


class SemesterResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    semester_id: int
    academic_year_id: int
    semester_number: int
    semester_name: str
