
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, String, Numeric, Identity,
    ForeignKey, UniqueConstraint, DateTime
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class AssessmentResult(Base):
    __tablename__ = "assessment_results"

    __table_args__ = (
        UniqueConstraint(
            "attempt_id",
            name="assessment_results_attempt_id_key"
        ),
    )

    result_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    attempt_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("student_attempts.attempt_id",
                   name="assessment_results_attempt_id_fkey"),
        nullable=False
    )

    total_marks_obtained: Mapped[Decimal] = mapped_column(
        Numeric(7, 2), nullable=False
    )

    evaluation_status: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
        server_default="pending"
    )

    evaluated_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )
