import secrets

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

from app.config import get_settings

_EXEMPT_PATHS = {"/health", "/docs", "/redoc", "/openapi.json"}


class ExtensionApiKeyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        if request.url.path in _EXEMPT_PATHS:
            return await call_next(request)

        key = request.headers.get("x-extension-api-key")
        expected_key = get_settings().extension_api_key
        if not key or not secrets.compare_digest(key, expected_key):
            return JSONResponse(status_code=401, content={"detail": "Unauthorized"})

        return await call_next(request)
