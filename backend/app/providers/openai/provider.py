from openai import AsyncOpenAI

from app.providers.base import LLMProvider
from app.providers.http_client import build_http_client
from app.providers.provider_error import ProviderError
from app.providers.provider_result import ProviderResult
from app.providers.system_prompt import SYSTEM_PROMPT


class OpenAIProvider(LLMProvider):
    def __init__(
        self,
        api_key: str,
        model: str,
        base_url: str | None = None,
        proxy_url: str | None = None,
    ) -> None:
        self._client = AsyncOpenAI(
            api_key=api_key, base_url=base_url, http_client=build_http_client(proxy_url)
        )
        self._model = model

    async def decode(self, brief_text: str) -> ProviderResult:
        try:
            response = await self._client.chat.completions.create(
                model=self._model,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": brief_text},
                ],
            )
        except Exception as exc:
            raise ProviderError(str(exc)) from exc

        raw_text = response.choices[0].message.content or ""
        return ProviderResult(raw_text=raw_text)
