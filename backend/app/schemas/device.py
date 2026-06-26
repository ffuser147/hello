from typing import Optional

from pydantic import BaseModel, Field


class DeviceCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    type: str = Field(..., pattern="^(light|switch|thermostat|sensor|camera|curtain)$")
    room_id: int | None = None
    icon: str | None = None
    attributes: dict | None = {}


class DeviceUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    room_id: int | None = None
    icon: str | None = None
    status: str | None = None
    attributes: dict | None = None


class DeviceControlRequest(BaseModel):
    action: str
    params: dict = {}


class DeviceResponse(BaseModel):
    id: int
    name: str
    type: str
    room_id: int | None = None
    icon: str | None = None
    status: str
    power: str
    attributes: dict | None = None
    created_at: str
    updated_at: str

    model_config = {"from_attributes": True}
