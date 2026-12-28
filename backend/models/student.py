
from sqlalchemy import (
    BigInteger, String, Boolean, Identity,
    ForeignKey, UniqueConstraint, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Student(Base):
    __tablename__ = "students"

    __table_args__ = (
        UniqueConstraint(
            "institution_id",
            "student_code",
            name="uq_institution_student"
        ),
    )

    student_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "institutions.institution_id",
            name="fk_student_institution"
        ),
        nullable=False
    )

    student_code: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    first_name: Mapped[str] = mapped_column(
        String(80), nullable=False
    )

    last_name: Mapped[str | None] = mapped_column(
        String(80), nullable=True
    )

    email: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    is_active: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("TRUE")
    )
