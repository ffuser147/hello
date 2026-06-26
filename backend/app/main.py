from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import auth, rooms, devices, users, scenes, energy, alerts, knowledge, ws
from app.websocket.manager import ConnectionManager


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    app.state.ws_manager = ConnectionManager()
    yield
    # Shutdown
    await app.state.ws_manager.close_all()


def create_app() -> FastAPI:
    app = FastAPI(
        title="Smart Home Control Platform",
        description="智能家居控制平台 API",
        version="1.0.0",
        lifespan=lifespan,
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization"],
    )

    # Routers
    app.include_router(auth.router)
    app.include_router(users.router)
    app.include_router(rooms.router)
    app.include_router(devices.router)
    app.include_router(scenes.router)
    app.include_router(energy.router)
    app.include_router(alerts.router)
    app.include_router(knowledge.router)
    app.include_router(ws.router)

    return app


app = create_app()
