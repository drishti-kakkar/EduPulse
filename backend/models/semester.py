from sqlalchemy import (
    BigInteger,
    SmallInteger,
    String,
    Identity,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Semester(Base):
    __tablename__ = "semesters"

    __table_args__ = (
        UniqueConstraint(
            "academic_year_id",
            "semester_number",
            name="uq_academic_year_semester"
        ),
    )

    semester_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    academic_year_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("academic_years.academic_year_id"),
        nullable=False
    )

    semester_number: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False
    )

    semester_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )