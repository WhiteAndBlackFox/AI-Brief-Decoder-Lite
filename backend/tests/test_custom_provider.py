import httpx
import pytest

from app.providers import ProviderError
from app.providers.custom import CustomProvider


async def test_custom_provider_returns_raw_text(monkeypatch):
    async def fake_post(self, url, headers=None, json=None):
        assert headers == {"Authorization": "Bearer secret"}
        assert json["brief_text"] == "some brief"
        assert "system_prompt" in json
        return httpx.Response(200, json={"text": "raw text"}, request=httpx.Request("POST", url))

    monkeypatch.setattr(httpx.AsyncClient, "post", fake_post)

    provider = CustomProvider(base_url="http://custom.local/decode", api_key="secret")
    result = await provider.decode("some brief")

    assert result.raw_text == "raw text"


async def test_custom_provider_omits_auth_header_without_api_key(monkeypatch):
    async def fake_post(self, url, headers=None, json=None):
        assert headers == {}
        return httpx.Response(200, json={"text": "raw text"}, request=httpx.Request("POST", url))

    monkeypatch.setattr(httpx.AsyncClient, "post", fake_post)

    provider = CustomProvider(base_url="http://custom.local/decode")
    await provider.decode("some brief")


async def test_custom_provider_wraps_transport_errors(monkeypatch):
    async def fake_post(self, url, headers=None, json=None):
        raise httpx.ConnectError("boom", request=httpx.Request("POST", url))

    monkeypatch.setattr(httpx.AsyncClient, "post", fake_post)

    provider = CustomProvider(base_url="http://custom.local/decode")

    with pytest.raises(ProviderError):
        await provider.decode("some brief")


async def test_custom_provider_wraps_http_status_errors(monkeypatch):
    async def fake_post(self, url, headers=None, json=None):
        return httpx.Response(500, json={"detail": "boom"}, request=httpx.Request("POST", url))

    monkeypatch.setattr(httpx.AsyncClient, "post", fake_post)

    provider = CustomProvider(base_url="http://custom.local/decode")

    with pytest.raises(ProviderError):
        await provider.decode("some brief")


async def test_custom_provider_routes_through_configured_proxy(monkeypatch):
    captured_kwargs = {}
    original_init = httpx.AsyncClient.__init__

    def fake_init(self, *args, **kwargs):
        captured_kwargs.update(kwargs)
        original_init(self, *args, **kwargs)

    async def fake_post(self, url, headers=None, json=None):
        return httpx.Response(200, json={"text": "raw text"}, request=httpx.Request("POST", url))

    monkeypatch.setattr(httpx.AsyncClient, "__init__", fake_init)
    monkeypatch.setattr(httpx.AsyncClient, "post", fake_post)

    provider = CustomProvider(
        base_url="http://custom.local/decode", proxy_url="http://proxy.local:8080"
    )
    await provider.decode("some brief")

    assert captured_kwargs.get("proxy") == "http://proxy.local:8080"
