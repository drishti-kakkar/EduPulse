
from datetime import date

from pydantic import BaseModel, ConfigDict, Field, model_validator


class AcademicSessionCreate(BaseModel):
    institution_id: int = Field(gt=0)
    session_name: str = Field(min_length=1)
    start_date: date
    end_date: date
    is_active: bool | None = True

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be later than start_date.")
        return self


class AcademicSessionUpdate(BaseModel):
    session_name: str | None = Field(default=None, min_length=1)
    start_date: date | None = None
    end_date: date | None = None
    is_active: bool | None = None


class AcademicSessionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    session_id: int
    institution_id: int
    session_name: str
    start_date: date
    end_date: date
    is_active: bool | None
