from sqlalchemy import (
    BigInteger,
    String,
    Boolean,
    Identity,
    ForeignKey,
    UniqueConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Division(Base):
    __tablename__ = "divisions"

    __table_args__ = (
        UniqueConstraint(
            "semester_id",
            "division_code",
            name="uq_semester_division"
        ),
    )

    division_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    semester_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("semesters.semester_id"),
        nullable=False
    )

    division_name: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    division_code: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    is_active: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("TRUE")
    )