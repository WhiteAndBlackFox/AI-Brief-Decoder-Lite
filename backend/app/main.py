from fastapi import FastAPI

from app.exception_handlers import register_exception_handlers
from app.routers import briefs, health


def create_app() -> FastAPI:
    app = FastAPI(title="AI Brief Decoder Lite")
    app.include_router(health.router)
    app.include_router(briefs.router)
    register_exception_handlers(app)
    return app


app = create_app()
