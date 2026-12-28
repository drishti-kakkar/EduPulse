
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger, Numeric, Text, Identity,
    ForeignKey, DateTime, func
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class MarksAuditLog(Base):
    __tablename__ = "marks_audit_logs"

    audit_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    result_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "assessment_results.result_id",
            name="marks_audit_logs_result_id_fkey"
        ),
        nullable=False
    )

    changed_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "teachers.teacher_id",
            name="marks_audit_logs_changed_by_fkey"
        ),
        nullable=False
    )

    previous_marks: Mapped[Decimal | None] = mapped_column(
        Numeric(7, 2), nullable=True
    )

    updated_marks: Mapped[Decimal] = mapped_column(
        Numeric(7, 2), nullable=False
    )

    change_reason: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    changed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
