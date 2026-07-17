import httpx


def build_http_client(proxy_url: str | None) -> httpx.AsyncClient | None:
    if proxy_url is None:
        return None
    return httpx.AsyncClient(proxy=proxy_url)
