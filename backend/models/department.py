from sqlalchemy import (
    BigInteger,
    String,
    Boolean,
    DateTime,
    Identity,
    ForeignKey,
    UniqueConstraint,
    func,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Department(Base):
    __tablename__ = "departments"

    __table_args__ = (
        UniqueConstraint(
            "institution_id",
            "department_code",
            name="uq_institution_department_code"
        ),
    )

    department_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "institutions.institution_id",
            name="fk_department_institution"
        ),
        nullable=False
    )

    department_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    department_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    is_active: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("TRUE")
    )

    created_at: Mapped[DateTime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )