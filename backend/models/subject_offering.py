from sqlalchemy import (
    BigInteger,
    Identity,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class SubjectOffering(Base):
    __tablename__ = "subject_offerings"

    __table_args__ = (
        UniqueConstraint(
            "subject_id",
            "division_id",
            "session_id",
            name="subject_offerings_subject_id_division_id_session_id_key"
        ),
    )

    offering_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    subject_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("subjects.subject_id"),
        nullable=False
    )

    division_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("divisions.division_id"),
        nullable=False
    )

    session_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("academic_sessions.session_id"),
        nullable=False
    )