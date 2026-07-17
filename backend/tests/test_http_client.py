import httpx

from app.providers.http_client import build_http_client


def test_build_http_client_returns_none_without_proxy():
    assert build_http_client(None) is None


def test_build_http_client_returns_client_configured_with_proxy():
    client = build_http_client("http://proxy.local:8080")

    assert isinstance(client, httpx.AsyncClient)
