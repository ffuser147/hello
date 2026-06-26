from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import SysUser
from app.schemas.alert import AlertResponse
from app.schemas.common import ApiResponse
from app.services.alert_service import AlertService

router = APIRouter(prefix="/api/alerts", tags=["Alerts"])


def get_alert_service(
    request: Request,
    db: Session = Depends(get_db),
) -> AlertService:
    ws_manager = getattr(request.app.state, "ws_manager", None)
    return AlertService(db, ws_manager)


@router.get("", response_model=ApiResponse[list[AlertResponse]])
def list_alerts(
    is_read: bool | None = None,
    level: str | None = None,
    svc: AlertService = Depends(get_alert_service),
    current_user: SysUser = Depends(get_current_user),
):
    alerts = svc.list_alerts(current_user.id, is_read, level)
    return ApiResponse(data=alerts)


@router.get("/unread-count", response_model=ApiResponse[int])
def unread_count(
    svc: AlertService = Depends(get_alert_service),
    current_user: SysUser = Depends(get_current_user),
):
    count = svc.get_unread_count(current_user.id)
    return ApiResponse(data=count)


@router.put("/{alert_id}/read", response_model=ApiResponse[None])
def mark_read(
    alert_id: int,
    svc: AlertService = Depends(get_alert_service),
    current_user: SysUser = Depends(get_current_user),
):
    ok = svc.mark_read(alert_id, current_user.id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found")
    return ApiResponse(message="Alert marked as read")


@router.put("/read-all", response_model=ApiResponse[int])
def mark_all_read(
    svc: AlertService = Depends(get_alert_service),
    current_user: SysUser = Depends(get_current_user),
):
    count = svc.mark_all_read(current_user.id)
    return ApiResponse(data=count, message=f"{count} alerts marked as read")
