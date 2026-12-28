
from datetime import datetime

from sqlalchemy import (
    BigInteger, String, Identity, ForeignKey,
    DateTime, func, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class StudentAttempt(Base):
    __tablename__ = "student_attempts"

    attempt_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    assessment_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("assessments.assessment_id",
                   name="student_attempts_assessment_id_fkey"),
        nullable=False
    )

    student_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("students.student_id",
                   name="student_attempts_student_id_fkey"),
        nullable=False
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )

    submitted_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )

    attempt_status: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
        server_default=text("'in_progress'")
    )
