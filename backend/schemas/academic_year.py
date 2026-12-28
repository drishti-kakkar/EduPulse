
from pydantic import BaseModel, ConfigDict, Field


class AcademicYearCreate(BaseModel):
    program_id: int
    year_number: int = Field(gt=0)
    year_name: str


class AcademicYearUpdate(BaseModel):
    year_number: int | None = Field(default=None, gt=0)
    year_name: str | None = None


class AcademicYearResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    academic_year_id: int
    program_id: int
    year_number: int
    year_name: str
