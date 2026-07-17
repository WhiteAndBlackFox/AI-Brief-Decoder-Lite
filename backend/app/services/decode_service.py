import json
import logging

from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession

from app.enums import ErrorCode, RunStatus
from app.models import DecodeRun
from app.providers import LLMProvider, ProviderError
from app.schemas import BriefDecodeResult
from app.services.error_messages import SAFE_ERROR_MESSAGES
from app.services.prompt_injection_guard import is_prompt_injection_attempt

logger = logging.getLogger(__name__)


async def decode_brief(session: AsyncSession, provider: LLMProvider, input_text: str) -> DecodeRun:
    if is_prompt_injection_attempt(input_text):
        logger.warning("Blocked input matching a credential-disclosure prompt injection pattern")
        return await _persist(session, input_text, error_code=ErrorCode.unsafe_input)

    try:
        provider_result = await provider.decode(input_text)
    except ProviderError:
        logger.exception("Provider call failed")
        return await _persist(session, input_text, error_code=ErrorCode.provider_error)

    raw_text = provider_result.raw_text

    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError:
        logger.exception("Provider returned malformed JSON")
        return await _persist(
            session, input_text, raw_provider_output=raw_text, error_code=ErrorCode.invalid_json
        )

    try:
        structured_result = BriefDecodeResult.model_validate(parsed)
    except ValidationError:
        logger.exception("Provider output failed schema validation")
        return await _persist(
            session,
            input_text,
            raw_provider_output=raw_text,
            error_code=ErrorCode.schema_validation_error,
        )

    return await _persist(
        session, input_text, raw_provider_output=raw_text, structured_result=structured_result
    )


async def _persist(
    session: AsyncSession,
    input_text: str,
    *,
    raw_provider_output: str | None = None,
    structured_result: BriefDecodeResult | None = None,
    error_code: ErrorCode | None = None,
) -> DecodeRun:
    run = DecodeRun(
        status=RunStatus.failed if error_code else RunStatus.succeeded,
        input_text=input_text,
        structured_result=structured_result.model_dump(mode="json") if structured_result else None,
        raw_provider_output=raw_provider_output,
        error_code=error_code,
        error_message=SAFE_ERROR_MESSAGES[error_code] if error_code else None,
    )
    session.add(run)
    await session.commit()
    await session.refresh(run)
    return run
