from sqlalchemy import (
    BigInteger,
    SmallInteger,
    String,
    Boolean,
    Identity,
    ForeignKey,
    UniqueConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Program(Base):
    __tablename__ = "programs"

    __table_args__ = (
        UniqueConstraint(
            "institution_id",
            "program_code",
            name="uq_institution_program_code"
        ),
    )

    program_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("institutions.institution_id"),
        nullable=False
    )

    department_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("departments.department_id"),
        nullable=False
    )

    program_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    program_code: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    duration_years: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False
    )

    is_active: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("TRUE")
    )