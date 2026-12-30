
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    Boolean,
    DateTime,
    Identity,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    func,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class User(Base):
    __tablename__ = "users"

    __table_args__ = (
        UniqueConstraint(
            "email",
            name="uq_user_email"
        ),
        CheckConstraint(
            "role IN ('admin', 'teacher', 'student')",
            name="ck_user_role"
        ),
        CheckConstraint(
            "student_id IS NULL OR teacher_id IS NULL",
            name="ck_user_single_academic_identity"
        ),
    )

    user_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "institutions.institution_id",
            name="fk_user_institution"
        ),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    student_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey(
            "students.student_id",
            name="fk_user_student"
        ),
        nullable=True
    )

    teacher_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey(
            "teachers.teacher_id",
            name="fk_user_teacher"
        ),
        nullable=True
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("TRUE")
    )

    created_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
