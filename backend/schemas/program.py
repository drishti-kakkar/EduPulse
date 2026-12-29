
from pydantic import BaseModel, ConfigDict, Field


class ProgramCreate(BaseModel):
    institution_id: int
    department_id: int
    program_name: str
    program_code: str
    duration_years: int = Field(gt=0)


class ProgramUpdate(BaseModel):
    department_id: int | None = None
    program_name: str | None = None
    program_code: str | None = None
    duration_years: int | None = Field(default=None, gt=0)
    is_active: bool | None = None


class ProgramResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    program_id: int
    institution_id: int
    department_id: int
    program_name: str
    program_code: str
    duration_years: int
    is_active: bool | None

class DivisionStructureResponse(BaseModel):
    division_id: int
    division_name: str
    division_code: str
    is_active: bool | None


class SemesterStructureResponse(BaseModel):
    semester_id: int
    semester_number: int
    semester_name: str
    divisions: list[DivisionStructureResponse] = []


class AcademicYearStructureResponse(BaseModel):
    academic_year_id: int
    year_number: int
    year_name: str
    semesters: list[SemesterStructureResponse] = []


class ProgramStructureResponse(BaseModel):
    program_id: int
    program_name: str
    program_code: str
    duration_years: int
    academic_years: list[AcademicYearStructureResponse] = []

class ProgramListResponse(BaseModel):
    items: list[ProgramResponse] = Field(default_factory=list)
    total: int
    limit: int
    offset: int