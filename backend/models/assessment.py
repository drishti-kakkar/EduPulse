
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, Integer, String, Numeric, Identity,
    ForeignKey, DateTime, func, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Assessment(Base):
    __tablename__ = "assessments"

    assessment_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    offering_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("subject_offerings.offering_id",
                   name="assessments_offering_id_fkey"),
        nullable=False
    )

    created_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("teachers.teacher_id",
                   name="assessments_created_by_fkey"),
        nullable=False
    )

    assessment_title: Mapped[str] = mapped_column(
        String(200), nullable=False
    )

    assessment_type: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    total_marks: Mapped[Decimal] = mapped_column(
        Numeric(7, 2), nullable=False
    )

    duration_minutes: Mapped[int | None] = mapped_column(
        Integer, nullable=True
    )

    assessment_status: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
        server_default=text("'draft'")
    )

    created_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
