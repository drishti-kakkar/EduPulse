
from sqlalchemy import (
    BigInteger, String, Text, Identity,
    ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Topic(Base):
    __tablename__ = "topics"

    __table_args__ = (
        UniqueConstraint(
            "subject_id",
            "topic_code",
            name="topics_subject_id_topic_code_key"
        ),
    )

    topic_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )

    subject_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("subjects.subject_id",
                   name="topics_subject_id_fkey"),
        nullable=False
    )

    topic_name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    topic_code: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )
