import uuid
from datetime import datetime

from sqlalchemy import JSON, DateTime, Text
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.db.base import Base
from app.enums import ErrorCode, RunStatus


class DecodeRun(Base):
    __tablename__ = "decode_runs"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    status: Mapped[RunStatus] = mapped_column(
        SqlEnum(RunStatus, name="run_status", values_callable=lambda enum: [e.value for e in enum])
    )
    input_text: Mapped[str] = mapped_column(Text)
    structured_result: Mapped[dict | None] = mapped_column(
        JSON().with_variant(JSONB, "postgresql"), default=None
    )
    raw_provider_output: Mapped[str | None] = mapped_column(Text, default=None)
    error_code: Mapped[ErrorCode | None] = mapped_column(
        SqlEnum(ErrorCode, name="error_code", values_callable=lambda enum: [e.value for e in enum]),
        default=None,
    )
    error_message: Mapped[str | None] = mapped_column(Text, default=None)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
