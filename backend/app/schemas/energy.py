from datetime import datetime

from pydantic import BaseModel


class EnergyQuery(BaseModel):
    device_id: int | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None


class EnergyResponse(BaseModel):
    id: int
    device_id: int
    power_usage: float
    recorded_at: str

    model_config = {"from_attributes": True}


class EnergyStatsResponse(BaseModel):
    total: float
    average: float
    count: int
