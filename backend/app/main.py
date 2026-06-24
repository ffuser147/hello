from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.database import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Home Platform API",
    description="API for Smart Home Control Platform",
    version="1.0.0"
)

# Include routers
app.include_router(auth_router)