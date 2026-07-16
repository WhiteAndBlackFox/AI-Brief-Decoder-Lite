from abc import ABC, abstractmethod

from app.providers.provider_result import ProviderResult


class LLMProvider(ABC):
    @abstractmethod
    async def decode(self, brief_text: str) -> ProviderResult: ...
