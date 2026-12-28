from sqlalchemy import (
    BigInteger,
    String,
    Boolean,
    Numeric,
    Identity,
    ForeignKey,
    UniqueConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Subject(Base):
    __tablename__ = "subjects"

    __table_args__ = (
        UniqueConstraint(
            "institution_id",
            "subject_code",
            name="subjects_institution_id_subject_code_key"
        ),
    )

    subject_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("institutions.institution_id"),
        nullable=False
    )

    subject_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    subject_code: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    credits: Mapped[float | None] = mapped_column(
        Numeric(4, 1),
        nullable=True
    )

    is_active: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("TRUE")
    )