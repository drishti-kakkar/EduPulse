from sqlalchemy import (
    BigInteger,
    String,
    Boolean,
    Date,
    Identity,
    ForeignKey,
    UniqueConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class AcademicSession(Base):
    __tablename__ = "academic_sessions"

    __table_args__ = (
        UniqueConstraint(
            "institution_id",
            "session_name",
            name="uq_institution_session"
        ),
    )

    session_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("institutions.institution_id"),
        nullable=False
    )

    session_name: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    start_date: Mapped[Date] = mapped_column(
        Date,
        nullable=False
    )

    end_date: Mapped[Date] = mapped_column(
        Date,
        nullable=False
    )

    is_active: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("TRUE")
    )