
from datetime import datetime

from sqlalchemy import (
    BigInteger, String, Text, Identity,
    ForeignKey, DateTime, func, text
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class LearningResource(Base):
    __tablename__ = "learning_resources"

    resource_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "institutions.institution_id",
            name="learning_resources_institution_id_fkey"
        ),
        nullable=False
    )

    topic_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "topics.topic_id",
            name="learning_resources_topic_id_fkey"
        ),
        nullable=False
    )

    created_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "teachers.teacher_id",
            name="learning_resources_created_by_fkey"
        ),
        nullable=False
    )

    resource_title: Mapped[str] = mapped_column(
        String(200), nullable=False
    )

    resource_type: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    resource_url: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    approval_status: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
        server_default=text("'pending'")
    )

    created_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp()
    )
