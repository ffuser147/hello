from pydantic import BaseModel


class AlertResponse(BaseModel):
    id: int
    device_id: int | None = None
    type: str
    message: str
    level: str
    is_read: bool
    created_at: str

    model_config = {"from_attributes": True}
