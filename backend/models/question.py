
from decimal import Decimal

from sqlalchemy import (
    BigInteger, String, Integer, Text, Numeric,
    Identity, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Question(Base):
    __tablename__ = "questions"

    __table_args__ = (
        UniqueConstraint(
            "assessment_id",
            "question_order",
            name="questions_assessment_id_question_order_key"
        ),
    )

    question_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    assessment_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("assessments.assessment_id",
                   name="questions_assessment_id_fkey"),
        nullable=False
    )

    question_text: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    question_type: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    marks: Mapped[Decimal] = mapped_column(
        Numeric(6, 2), nullable=False
    )

    topic_name: Mapped[str | None] = mapped_column(
        String(150), nullable=True
    )

    question_order: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    topic_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("topics.topic_id",
                   name="questions_topic_id_fkey"),
        nullable=True
    )
