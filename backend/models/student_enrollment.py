
from datetime import date

from sqlalchemy import (
    BigInteger, Identity, ForeignKey, UniqueConstraint,
    Date, String, func, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class StudentEnrollment(Base):
    __tablename__ = "student_enrollments"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "session_id",
            name="uq_student_session"
        ),
    )

    enrollment_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "students.student_id",
            name="fk_enrollment_student"
        ),
        nullable=False
    )

    session_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "academic_sessions.session_id",
            name="fk_enrollment_session"
        ),
        nullable=False
    )

    division_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "divisions.division_id",
            name="fk_enrollment_division"
        ),
        nullable=False
    )

    enrollment_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
        server_default=func.current_date()
    )

    enrollment_status: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
        server_default=text("'active'")
    )
