from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.enums import ErrorCode, RunStatus
from app.schemas.responses.brief_decode_result import BriefDecodeResult


class RunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    status: RunStatus
    structured_result: BriefDecodeResult | None
    error_code: ErrorCode | None
    error_message: str | None
    created_at: datetime
    updated_at: datetime
