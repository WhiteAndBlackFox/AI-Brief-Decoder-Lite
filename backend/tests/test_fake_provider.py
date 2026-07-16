import json

import pytest
from pydantic import ValidationError

from app.enums import FakeProviderMode
from app.providers import FakeProvider, ProviderError
from app.schemas import BriefDecodeResult

_BRIEF = (
    "We need a landing page for a B2B SaaS analytics product. "
    "The page should explain the product, include pricing teaser, "
    "capture emails, and be ready in 2 weeks. "
    "Budget is limited. We also need copy suggestions and basic SEO."
)


async def test_valid_mode_returns_parseable_and_schema_valid_json():
    provider = FakeProvider(mode=FakeProviderMode.valid)

    result = await provider.decode(_BRIEF)
    parsed = json.loads(result.raw_text)
    decoded = BriefDecodeResult.model_validate(parsed)

    assert "Limited budget" in decoded.constraints
    assert any("email" in goal.lower() for goal in decoded.goals)


async def test_malformed_json_mode_fails_json_parsing():
    provider = FakeProvider(mode=FakeProviderMode.malformed_json)

    result = await provider.decode(_BRIEF)

    with pytest.raises(json.JSONDecodeError):
        json.loads(result.raw_text)


async def test_missing_fields_mode_fails_schema_validation():
    provider = FakeProvider(mode=FakeProviderMode.missing_fields)

    result = await provider.decode(_BRIEF)
    parsed = json.loads(result.raw_text)

    assert "goals" not in parsed
    with pytest.raises(ValidationError):
        BriefDecodeResult.model_validate(parsed)


async def test_invalid_severity_mode_fails_schema_validation():
    provider = FakeProvider(mode=FakeProviderMode.invalid_severity)

    result = await provider.decode(_BRIEF)
    parsed = json.loads(result.raw_text)

    assert parsed["risks"][0]["severity"] == "critical"
    with pytest.raises(ValidationError):
        BriefDecodeResult.model_validate(parsed)


async def test_error_mode_raises_provider_error():
    provider = FakeProvider(mode=FakeProviderMode.error)

    with pytest.raises(ProviderError):
        await provider.decode(_BRIEF)
