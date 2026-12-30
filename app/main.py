from fastapi import FastAPI

from app.api.routes.additions import router as additions_router


def create_app() -> FastAPI:
    app = FastAPI(title="Calculator API", version="0.1.0")
    app.include_router(additions_router, prefix="/api/v1")
    return app


app = create_app()
