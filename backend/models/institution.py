from sqlalchemy import BigInteger, String, Boolean, DateTime, Identity, func, text
from sqlalchemy.orm import Mapped, mapped_column

from database import Base
from datetime import datetime


class Institution(Base):
    __tablename__ = "institutions"

    institution_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    institution_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    institution_code: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    is_active: Mapped[bool | None] = mapped_column(
    Boolean,
    nullable=True,
    server_default=text("TRUE")
)

    created_at: Mapped[datetime | None] = mapped_column(
    DateTime,
    nullable=True,
    server_default=func.current_timestamp()
)