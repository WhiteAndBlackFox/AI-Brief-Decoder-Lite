import httpx

from app.providers.base import LLMProvider
from app.providers.provider_error import ProviderError
from app.providers.provider_result import ProviderResult
from app.providers.system_prompt import SYSTEM_PROMPT


class CustomProvider(LLMProvider):
    def __init__(
        self, base_url: str, api_key: str | None = None, proxy_url: str | None = None
    ) -> None:
        self._base_url = base_url
        self._api_key = api_key
        self._proxy_url = proxy_url

    async def decode(self, brief_text: str) -> ProviderResult:
        headers = {"Authorization": f"Bearer {self._api_key}"} if self._api_key else {}
        try:
            async with httpx.AsyncClient(timeout=30, proxy=self._proxy_url) as client:
                response = await client.post(
                    self._base_url,
                    headers=headers,
                    json={"system_prompt": SYSTEM_PROMPT, "brief_text": brief_text},
                )
                response.raise_for_status()
                data = response.json()
        except Exception as exc:
            raise ProviderError(str(exc)) from exc

        return ProviderResult(raw_text=data.get("text", ""))
