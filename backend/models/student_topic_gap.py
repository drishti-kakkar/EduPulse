
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, Integer, String, Numeric, Identity,
    ForeignKey, DateTime, func, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class StudentTopicGap(Base):
    __tablename__ = "student_topic_gaps"

    gap_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "students.student_id",
            name="student_topic_gaps_student_id_fkey"
        ),
        nullable=False
    )

    topic_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "topics.topic_id",
            name="student_topic_gaps_topic_id_fkey"
        ),
        nullable=False
    )

    assessment_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey(
            "assessments.assessment_id",
            name="student_topic_gaps_assessment_id_fkey"
        ),
        nullable=True
    )

    confidence_score: Mapped[Decimal | None] = mapped_column(
        Numeric(5, 2), nullable=True
    )

    evidence_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        server_default=text("1")
    )

    gap_status: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
        server_default=text("'identified'")
    )

    detected_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
