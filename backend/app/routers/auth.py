from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.auth import LoginRequest, RefreshRequest, RegisterRequest, TokenResponse
from app.schemas.common import ApiResponse
from app.schemas.user import UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Auth"])


@router.post("/register", response_model=ApiResponse[UserResponse])
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    user = service.register(req)
    return ApiResponse(data=user, message="Registration successful")


@router.post("/login", response_model=ApiResponse[TokenResponse])
def login(req: LoginRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    tokens = service.login(req)
    return ApiResponse(data=tokens, message="Login successful")


@router.post("/refresh", response_model=ApiResponse[TokenResponse])
def refresh(req: RefreshRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    tokens = service.refresh(req.refresh_token)
    return ApiResponse(data=tokens, message="Token refreshed")
