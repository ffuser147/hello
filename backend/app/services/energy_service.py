from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.device import Device
from app.models.energy_record import EnergyRecord
from app.models.room import Room


class EnergyService:
    def __init__(self, db: Session):
        self.db = db

    def query_records(
        self, user_id: int, device_id: int | None = None,
        start_date: datetime | None = None, end_date: datetime | None = None,
    ):
        query = (
            self.db.query(EnergyRecord)
            .join(Device)
            .join(Room)
            .filter(Room.user_id == user_id)
        )
        if device_id:
            query = query.filter(EnergyRecord.device_id == device_id)
        if start_date:
            query = query.filter(EnergyRecord.recorded_at >= start_date)
        if end_date:
            query = query.filter(EnergyRecord.recorded_at <= end_date)
        return query.order_by(EnergyRecord.recorded_at.desc()).limit(500).all()

    def get_stats(self, user_id: int, start_date: datetime | None = None, end_date: datetime | None = None):
        query = (
            self.db.query(
                func.sum(EnergyRecord.power_usage).label("total"),
                func.avg(EnergyRecord.power_usage).label("average"),
                func.count(EnergyRecord.id).label("count"),
            )
            .join(Device)
            .join(Room)
            .filter(Room.user_id == user_id)
        )
        if start_date:
            query = query.filter(EnergyRecord.recorded_at >= start_date)
        if end_date:
            query = query.filter(EnergyRecord.recorded_at <= end_date)
        result = query.first()
        return {
            "total": float(result.total or 0),
            "average": float(result.average or 0),
            "count": result.count or 0,
        }
