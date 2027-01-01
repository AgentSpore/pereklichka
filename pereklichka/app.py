from fastapi import FastAPI, Request, Response
from starlette.middleware.base import RequestResponseEndpoint

from pereklichka.alice.router import router as alice_router
from pereklichka.bot.runtime import lifespan
from pereklichka.config import Settings
from pereklichka.db.session import create_sessionmaker
from pereklichka.privacy import router as privacy_router
from pereklichka.search import router as search_router


def create_app(settings: Settings) -> FastAPI:
    app = FastAPI(title="Перекличка", lifespan=lifespan)
    app.state.settings = settings
    app.state.sessionmaker = create_sessionmaker(settings.database_url)
    app.include_router(alice_router)
    app.include_router(privacy_router)
    app.include_router(search_router)

    @app.middleware("http")
    async def public_only(request: Request, call_next: RequestResponseEndpoint) -> Response:
        response = await call_next(request)
        if request.url.path not in {"/", "/robots.txt", "/sitemap.xml"}:
            response.headers["X-Robots-Tag"] = "noindex, nofollow"
        return response

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app
