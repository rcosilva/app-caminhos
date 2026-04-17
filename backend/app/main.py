"""FastAPI app — App Caminhos."""
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.db import init_db
from app.routers import auth, dashboard, export, forms, scans, settings as settings_router, submissions

# Frontend build output
_FRONTEND_DIST = Path(__file__).parent.parent.parent / "frontend" / "dist"


def create_app() -> FastAPI:
    init_db()

    app = FastAPI(title="App Caminhos", version="0.1.0")

    # Rede local: libera CORS para qualquer origem da LAN (ajustar em produção).
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth.router)
    app.include_router(forms.router)
    app.include_router(submissions.router)
    app.include_router(export.router)
    app.include_router(dashboard.router)
    app.include_router(settings_router.router)
    app.include_router(scans.router)

    @app.get("/api/health")
    def health():
        return {"ok": True}

    # Serve frontend static assets when dist/ exists (produção / rede local).
    if _FRONTEND_DIST.is_dir():
        app.mount(
            "/assets",
            StaticFiles(directory=str(_FRONTEND_DIST / "assets")),
            name="assets",
        )

        @app.get("/{full_path:path}", include_in_schema=False)
        def serve_spa(full_path: str):
            # Arquivos estáticos na raiz do dist (favicon, icons.svg etc.)
            candidate = _FRONTEND_DIST / full_path
            if candidate.is_file():
                return FileResponse(str(candidate))
            return FileResponse(str(_FRONTEND_DIST / "index.html"))

    return app


app = create_app()
