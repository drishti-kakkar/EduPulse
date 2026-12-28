
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class QuestionCreate(BaseModel):
    assessment_id: int
    question_text: str
    question_type: str
    marks: Decimal = Field(gt=0)
    topic_name: str | None = None
    question_order: int = Field(gt=0)
    topic_id: int | None = None


class QuestionUpdate(BaseModel):
    question_text: str | None = None
    question_type: str | None = None
    marks: Decimal | None = Field(default=None, gt=0)
    topic_name: str | None = None
    question_order: int | None = Field(default=None, gt=0)
    topic_id: int | None = None


class QuestionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    question_id: int
    assessment_id: int
    question_text: str
    question_type: str
    marks: Decimal
    topic_name: str | None
    question_order: int
    topic_id: int | None
