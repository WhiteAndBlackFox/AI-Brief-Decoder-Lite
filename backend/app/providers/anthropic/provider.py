from anthropic import AsyncAnthropic

from app.providers.base import LLMProvider
from app.providers.http_client import build_http_client
from app.providers.provider_error import ProviderError
from app.providers.provider_result import ProviderResult
from app.providers.system_prompt import SYSTEM_PROMPT


class AnthropicProvider(LLMProvider):
    def __init__(self, api_key: str, model: str, proxy_url: str | None = None) -> None:
        self._client = AsyncAnthropic(api_key=api_key, http_client=build_http_client(proxy_url))
        self._model = model

    async def decode(self, brief_text: str) -> ProviderResult:
        try:
            response = await self._client.messages.create(
                model=self._model,
                max_tokens=1024,
                system=SYSTEM_PROMPT,
                messages=[{"role": "user", "content": brief_text}],
            )
        except Exception as exc:
            raise ProviderError(str(exc)) from exc

        raw_text = "".join(block.text for block in response.content if block.type == "text")
        return ProviderResult(raw_text=raw_text)
