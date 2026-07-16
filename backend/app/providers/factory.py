from app.config import Settings
from app.enums import ProviderName
from app.providers.anthropic import AnthropicProvider
from app.providers.base import LLMProvider
from app.providers.fake import FakeProvider
from app.providers.openai import OpenAIProvider


def get_provider(settings: Settings) -> LLMProvider:
    if settings.provider == ProviderName.fake:
        return FakeProvider(mode=settings.fake_provider_mode)

    if settings.provider == ProviderName.anthropic:
        if not settings.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY is required when PROVIDER=anthropic")
        return AnthropicProvider(api_key=settings.anthropic_api_key, model=settings.anthropic_model)

    if settings.provider == ProviderName.openai:
        if not settings.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required when PROVIDER=openai")
        return OpenAIProvider(api_key=settings.openai_api_key, model=settings.openai_model)

    raise ValueError(f"Unknown provider: {settings.provider}")
