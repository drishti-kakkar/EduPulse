
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Identity,
    ForeignKey,
    UniqueConstraint,
    DateTime,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class TeacherAssignment(Base):
    __tablename__ = "teacher_assignments"

    __table_args__ = (
        UniqueConstraint(
            "teacher_id",
            "offering_id",
            name="uq_teacher_offering"
        ),
    )

    assignment_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    teacher_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "teachers.teacher_id",
            name="fk_assignment_teacher"
        ),
        nullable=False
    )

    offering_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "subject_offerings.offering_id",
            name="fk_assignment_offering"
        ),
        nullable=False
    )

    assigned_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
