
from pydantic import BaseModel, ConfigDict, Field


class DivisionCreate(BaseModel):
    semester_id: int = Field(gt=0)
    division_name: str = Field(min_length=1, max_length=20)
    division_code: str = Field(min_length=1, max_length=30)


class DivisionUpdate(BaseModel):
    division_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=20
    )
    division_code: str | None = Field(
        default=None,
        min_length=1,
        max_length=30
    )
    is_active: bool | None = None


class DivisionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    division_id: int
    semester_id: int
    division_name: str
    division_code: str
    is_active: bool | None
