from pydantic import BaseModel, Field


class ErrorDetail(BaseModel):
    field: str | None = None
    message: str
    type: str | None = None


class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    message: str
    details: list[ErrorDetail] = Field(default_factory=list)
    path: str | None = None