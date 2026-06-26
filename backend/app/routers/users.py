from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_admin, get_current_user
from app.models.user import SysUser
from app.schemas.common import ApiResponse, PaginatedResponse
from app.schemas.user import UserResponse, UserUpdate

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/me", response_model=ApiResponse[UserResponse])
def get_me(current_user: SysUser = Depends(get_current_user)):
    return ApiResponse(data=current_user)


@router.put("/me", response_model=ApiResponse[UserResponse])
def update_me(
    req: UserUpdate,
    db: Session = Depends(get_db),
    current_user: SysUser = Depends(get_current_user),
):
    update_data = req.model_dump(exclude_unset=True)
    # Prevent users from changing their own role
    update_data.pop("role", None)
    update_data.pop("status", None)
    for key, value in update_data.items():
        setattr(current_user, key, value)
    db.commit()
    db.refresh(current_user)
    return ApiResponse(data=current_user, message="Profile updated")


@router.get("", response_model=ApiResponse[list[UserResponse]])
def list_users(
    db: Session = Depends(get_db),
    _admin: SysUser = Depends(get_current_admin),
):
    users = db.query(SysUser).order_by(SysUser.created_at.desc()).all()
    return ApiResponse(data=users)


@router.put("/{user_id}", response_model=ApiResponse[UserResponse])
def update_user(
    user_id: int,
    req: UserUpdate,
    db: Session = Depends(get_db),
    _admin: SysUser = Depends(get_current_admin),
):
    user = db.query(SysUser).filter(SysUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    update_data = req.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return ApiResponse(data=user, message="User updated")


@router.delete("/{user_id}", response_model=ApiResponse[None])
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: SysUser = Depends(get_current_admin),
):
    if user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot delete yourself")
    user = db.query(SysUser).filter(SysUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()
    return ApiResponse(message="User deleted")
