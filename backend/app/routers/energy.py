from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import SysUser
from app.schemas.common import ApiResponse
from app.schemas.energy import EnergyResponse, EnergyStatsResponse
from app.services.energy_service import EnergyService

router = APIRouter(prefix="/api/energy", tags=["Energy"])


def get_energy_service(db: Session = Depends(get_db)) -> EnergyService:
    return EnergyService(db)


@router.get("/records", response_model=ApiResponse[list[EnergyResponse]])
def query_records(
    device_id: int | None = Query(None),
    start_date: str | None = Query(None),
    end_date: str | None = Query(None),
    svc: EnergyService = Depends(get_energy_service),
    current_user: SysUser = Depends(get_current_user),
):
    start = datetime.fromisoformat(start_date) if start_date else None
    end = datetime.fromisoformat(end_date) if end_date else None
    records = svc.query_records(current_user.id, device_id, start, end)
    return ApiResponse(data=records)


@router.get("/stats", response_model=ApiResponse[EnergyStatsResponse])
def get_stats(
    start_date: str | None = Query(None),
    end_date: str | None = Query(None),
    svc: EnergyService = Depends(get_energy_service),
    current_user: SysUser = Depends(get_current_user),
):
    start = datetime.fromisoformat(start_date) if start_date else None
    end = datetime.fromisoformat(end_date) if end_date else None
    stats = svc.get_stats(current_user.id, start, end)
    return ApiResponse(data=stats)
