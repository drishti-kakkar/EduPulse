
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, String, Numeric, Identity,
    ForeignKey, UniqueConstraint, DateTime, func
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class AcademicReadiness(Base):
    __tablename__ = "academic_readiness"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "session_id",
            name="academic_readiness_student_id_session_id_key"
        ),
    )

    readiness_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("students.student_id",
                   name="academic_readiness_student_id_fkey"),
        nullable=False
    )

    session_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("academic_sessions.session_id",
                   name="academic_readiness_session_id_fkey"),
        nullable=False
    )

    readiness_score: Mapped[Decimal | None] = mapped_column(
        Numeric(5, 2), nullable=True
    )

    readiness_status: Mapped[str | None] = mapped_column(
        String(30), nullable=True
    )

    calculated_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
