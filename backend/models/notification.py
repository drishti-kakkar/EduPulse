
from datetime import datetime

from sqlalchemy import (
    BigInteger, String, Text, Boolean, Identity,
    ForeignKey, DateTime, func, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Notification(Base):
    __tablename__ = "notifications"

    notification_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    student_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "students.student_id",
            name="notifications_student_id_fkey"
        ),
        nullable=False
    )

    notification_title: Mapped[str] = mapped_column(
        String(200), nullable=False
    )

    notification_message: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    is_read: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text("FALSE")
    )

    created_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
