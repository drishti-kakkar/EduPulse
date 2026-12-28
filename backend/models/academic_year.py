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


class AcademicYear(Base):
    __tablename__ = "academic_years"

    __table_args__ = (
        UniqueConstraint(
            "program_id",
            "year_number",
             name="uq_program_year"
        ),
    )

    academic_year_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    program_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("programs.program_id"),
        nullable=False
    )

    year_number: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False
    )

    year_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )