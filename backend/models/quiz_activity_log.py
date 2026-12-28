
from datetime import datetime
from typing import Any

from sqlalchemy import (
    BigInteger, String, Identity, ForeignKey, DateTime, func
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class QuizActivityLog(Base):
    __tablename__ = "quiz_activity_logs"

    log_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    attempt_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("student_attempts.attempt_id",
                   name="quiz_activity_logs_attempt_id_fkey"),
        nullable=False
    )

    event_type: Mapped[str] = mapped_column(
        String(40), nullable=False
    )

    event_timestamp: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )

    event_details: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB, nullable=True
    )
