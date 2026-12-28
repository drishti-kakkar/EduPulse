
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class InstitutionCreate(BaseModel):
    institution_name: str
    institution_code: str
    email: EmailStr | None = None


class InstitutionUpdate(BaseModel):
    institution_name: str | None = None
    institution_code: str | None = None
    email: EmailStr | None = None
    is_active: bool | None = None


class InstitutionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    institution_id: int
    institution_name: str
    institution_code: str
    email: EmailStr | None
    is_active: bool | None
    created_at: datetime | None
