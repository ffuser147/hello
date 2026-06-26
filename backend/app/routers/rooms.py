from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import SysUser
from app.schemas.common import ApiResponse
from app.schemas.room import RoomCreate, RoomUpdate, RoomResponse
from app.services.room_service import RoomService

router = APIRouter(prefix="/api/rooms", tags=["Rooms"])

def get_room_service(db: Session = Depends(get_db)) -> RoomService:
    return RoomService(db)


@router.get("", response_model=ApiResponse[list[RoomResponse]])
def list_rooms(
    svc: RoomService = Depends(get_room_service),
    current_user: SysUser = Depends(get_current_user),
):
    rooms = svc.list_rooms(current_user.id)
    return ApiResponse(data=rooms)


@router.post("", response_model=ApiResponse[RoomResponse], status_code=status.HTTP_201_CREATED)
def create_room(
    req: RoomCreate,
    svc: RoomService = Depends(get_room_service),
    current_user: SysUser = Depends(get_current_user),
):
    room = svc.create_room(current_user.id, req)
    return ApiResponse(data=room, message="Room created")


@router.get("/{room_id}", response_model=ApiResponse[RoomResponse])
def get_room(
    room_id: int,
    svc: RoomService = Depends(get_room_service),
    current_user: SysUser = Depends(get_current_user),
):
    room = svc.get_room(room_id, current_user.id)
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    return ApiResponse(data=room)


@router.put("/{room_id}", response_model=ApiResponse[RoomResponse])
def update_room(
    room_id: int,
    req: RoomUpdate,
    svc: RoomService = Depends(get_room_service),
    current_user: SysUser = Depends(get_current_user),
):
    room = svc.update_room(room_id, current_user.id, req)
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    return ApiResponse(data=room, message="Room updated")


@router.delete("/{room_id}", response_model=ApiResponse[None])
def delete_room(
    room_id: int,
    svc: RoomService = Depends(get_room_service),
    current_user: SysUser = Depends(get_current_user),
):
    ok = svc.delete_room(room_id, current_user.id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
    return ApiResponse(message="Room deleted")
