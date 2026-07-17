import pytest

from app.config import Settings
from app.enums import ProviderName
from app.providers import (
    AnthropicProvider,
    CustomProvider,
    FakeProvider,
    OpenAIProvider,
    get_provider,
)


def test_factory_returns_fake_provider_by_default():
    settings = Settings(provider=ProviderName.fake)

    provider = get_provider(settings)

    assert isinstance(provider, FakeProvider)


def test_factory_returns_anthropic_provider_when_configured():
    settings = Settings(provider=ProviderName.anthropic, anthropic_api_key="sk-test")

    provider = get_provider(settings)

    assert isinstance(provider, AnthropicProvider)


def test_factory_returns_openai_provider_when_configured():
    settings = Settings(provider=ProviderName.openai, openai_api_key="sk-test")

    provider = get_provider(settings)

    assert isinstance(provider, OpenAIProvider)


def test_factory_raises_when_anthropic_key_missing():
    settings = Settings(provider=ProviderName.anthropic, anthropic_api_key=None)

    with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
        get_provider(settings)


def test_factory_raises_when_openai_key_missing():
    settings = Settings(provider=ProviderName.openai, openai_api_key=None)

    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        get_provider(settings)


def test_factory_returns_custom_provider_when_configured():
    settings = Settings(provider=ProviderName.custom, custom_provider_base_url="http://x/decode")

    provider = get_provider(settings)

    assert isinstance(provider, CustomProvider)


def test_factory_raises_when_custom_base_url_missing():
    settings = Settings(provider=ProviderName.custom, custom_provider_base_url=None)

    with pytest.raises(ValueError, match="CUSTOM_PROVIDER_BASE_URL"):
        get_provider(settings)
