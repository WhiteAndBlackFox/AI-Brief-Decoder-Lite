from openai import AsyncOpenAI

from app.providers.openai import OpenAIProvider


def test_openai_provider_passes_base_url_to_client(monkeypatch):
    captured_kwargs = {}
    original_init = AsyncOpenAI.__init__

    def fake_init(self, *args, **kwargs):
        captured_kwargs.update(kwargs)
        original_init(self, *args, **kwargs)

    monkeypatch.setattr(AsyncOpenAI, "__init__", fake_init)

    OpenAIProvider(api_key="sk-test", model="deepseek-chat", base_url="https://api.deepseek.com")

    assert captured_kwargs.get("base_url") == "https://api.deepseek.com"


def test_openai_provider_omits_base_url_by_default(monkeypatch):
    captured_kwargs = {}
    original_init = AsyncOpenAI.__init__

    def fake_init(self, *args, **kwargs):
        captured_kwargs.update(kwargs)
        original_init(self, *args, **kwargs)

    monkeypatch.setattr(AsyncOpenAI, "__init__", fake_init)

    OpenAIProvider(api_key="sk-test", model="gpt-4o-mini")

    assert captured_kwargs.get("base_url") is None
