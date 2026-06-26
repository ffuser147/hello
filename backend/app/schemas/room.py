from typing import Optional

from pydantic import BaseModel, Field


class RoomCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    icon: str | None = None
    sort_order: int = 0


class RoomUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    icon: str | None = None
    sort_order: int | None = None


class RoomResponse(BaseModel):
    id: int
    name: str
    icon: str | None = None
    user_id: int
    sort_order: int
    created_at: str
    updated_at: str

    model_config = {"from_attributes": True}
