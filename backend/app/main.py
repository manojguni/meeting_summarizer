from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import settings
from .db import Base, engine
from .routers import auth as auth_router
from .routers import meetings as meetings_router


def create_app() -> FastAPI:
    app = FastAPI(title="AI Meeting Summarizer", version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Create tables if not exist (simple for demo; use Alembic in prod)
    Base.metadata.create_all(bind=engine)

    app.include_router(auth_router.router)
    app.include_router(meetings_router.router)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


app = create_app()


