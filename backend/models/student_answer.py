
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, Text, Boolean, Numeric, Identity,
    ForeignKey, UniqueConstraint, DateTime, func
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class StudentAnswer(Base):
    __tablename__ = "student_answers"

    __table_args__ = (
        UniqueConstraint(
            "attempt_id",
            "question_id",
            name="student_answers_attempt_id_question_id_key"
        ),
    )

    answer_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    attempt_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("student_attempts.attempt_id",
                   name="student_answers_attempt_id_fkey"),
        nullable=False
    )

    question_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("questions.question_id",
                   name="student_answers_question_id_fkey"),
        nullable=False
    )

    answer_text: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    is_correct: Mapped[bool | None] = mapped_column(
        Boolean, nullable=True
    )

    marks_awarded: Mapped[Decimal | None] = mapped_column(
        Numeric(6, 2), nullable=True
    )

    answered_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
