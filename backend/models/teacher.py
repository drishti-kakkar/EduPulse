
from sqlalchemy import (
    BigInteger, String, Identity, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Teacher(Base):
    __tablename__ = "teachers"

    __table_args__ = (
        UniqueConstraint(
            "institution_id",
            "employee_code",
            name="teachers_institution_id_employee_code_key"
        ),
    )

    teacher_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "institutions.institution_id",
            name="teachers_institution_id_fkey"
        ),
        nullable=False
    )

    employee_code: Mapped[str] = mapped_column(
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
