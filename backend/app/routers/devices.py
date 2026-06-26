from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import SysUser
from app.schemas.common import ApiResponse
from app.schemas.device import DeviceControlRequest, DeviceCreate, DeviceResponse, DeviceUpdate
from app.services.device_service import DeviceService

router = APIRouter(prefix="/api/devices", tags=["Devices"])


def get_device_service(
    request: Request,
    db: Session = Depends(get_db),
) -> DeviceService:
    ws_manager = getattr(request.app.state, "ws_manager", None)
    return DeviceService(db, ws_manager)


@router.get("", response_model=ApiResponse[list[DeviceResponse]])
def list_devices(
    room_id: int | None = None,
    type: str | None = None,
    svc: DeviceService = Depends(get_device_service),
    current_user: SysUser = Depends(get_current_user),
):
    devices = svc.list_devices(current_user.id, room_id, type)
    return ApiResponse(data=devices)


@router.post("", response_model=ApiResponse[DeviceResponse], status_code=status.HTTP_201_CREATED)
def create_device(
    req: DeviceCreate,
    svc: DeviceService = Depends(get_device_service),
    current_user: SysUser = Depends(get_current_user),
):
    device = svc.create_device(current_user.id, req)
    return ApiResponse(data=device, message="Device created")


@router.get("/{device_id}", response_model=ApiResponse[DeviceResponse])
def get_device(
    device_id: int,
    svc: DeviceService = Depends(get_device_service),
    current_user: SysUser = Depends(get_current_user),
):
    device = svc.get_device(device_id, current_user.id)
    if not device:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Device not found")
    return ApiResponse(data=device)


@router.put("/{device_id}", response_model=ApiResponse[DeviceResponse])
def update_device(
    device_id: int,
    req: DeviceUpdate,
    svc: DeviceService = Depends(get_device_service),
    current_user: SysUser = Depends(get_current_user),
):
    device = svc.update_device(device_id, current_user.id, req)
    if not device:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Device not found")
    return ApiResponse(data=device, message="Device updated")


@router.delete("/{device_id}", response_model=ApiResponse[None])
def delete_device(
    device_id: int,
    svc: DeviceService = Depends(get_device_service),
    current_user: SysUser = Depends(get_current_user),
):
    ok = svc.delete_device(device_id, current_user.id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Device not found")
    return ApiResponse(message="Device deleted")


@router.post("/{device_id}/control", response_model=ApiResponse[DeviceResponse])
async def control_device(
    device_id: int,
    req: DeviceControlRequest,
    svc: DeviceService = Depends(get_device_service),
    current_user: SysUser = Depends(get_current_user),
):
    device = await svc.control_device(device_id, current_user.id, req.action, req.params)
    return ApiResponse(data=device, message=f"Device {req.action} executed")
