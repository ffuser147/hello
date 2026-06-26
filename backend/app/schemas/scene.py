from typing import Optional

from pydantic import BaseModel, Field


class SceneCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    icon: str | None = None
    is_auto: bool = False


class SceneUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    icon: str | None = None
    is_auto: bool | None = None
    status: int | None = None


class SceneRuleCreate(BaseModel):
    trigger_type: str = Field(..., pattern="^(manual|time|sensor)$")
    trigger_condition: dict | None = {}
    actions: dict | None = {}


class SceneRuleResponse(BaseModel):
    id: int
    scene_id: int
    trigger_type: str
    trigger_condition: dict | None = None
    actions: dict | None = None

    model_config = {"from_attributes": True}


class SceneResponse(BaseModel):
    id: int
    name: str
    icon: str | None = None
    user_id: int
    is_auto: bool
    status: int
    created_at: str
    updated_at: str
    rules: list[SceneRuleResponse] = []

    model_config = {"from_attributes": True}
