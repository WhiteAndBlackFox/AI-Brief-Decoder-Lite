import json

from app.enums import FakeProviderMode
from app.providers.base import LLMProvider
from app.providers.fake.result_builder import build_fake_result
from app.providers.provider_error import ProviderError
from app.providers.provider_result import ProviderResult


class FakeProvider(LLMProvider):
    def __init__(self, mode: FakeProviderMode = FakeProviderMode.valid) -> None:
        self._mode = mode

    async def decode(self, brief_text: str) -> ProviderResult:
        if self._mode == FakeProviderMode.error:
            raise ProviderError("Simulated fake provider failure")

        if self._mode == FakeProviderMode.malformed_json:
            return ProviderResult(raw_text="not valid json {{{")

        payload = build_fake_result(brief_text).model_dump(mode="json")

        if self._mode == FakeProviderMode.missing_fields:
            del payload["goals"]
        elif self._mode == FakeProviderMode.invalid_severity:
            payload["risks"][0]["severity"] = "critical"

        return ProviderResult(raw_text=json.dumps(payload))
