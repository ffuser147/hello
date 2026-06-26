from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import SysUser
from app.schemas.common import ApiResponse
from app.schemas.scene import SceneCreate, SceneResponse, SceneRuleCreate, SceneRuleResponse, SceneUpdate
from app.services.scene_service import SceneService

router = APIRouter(prefix="/api/scenes", tags=["Scenes"])


def get_scene_service(db: Session = Depends(get_db)) -> SceneService:
    return SceneService(db)


@router.get("", response_model=ApiResponse[list[SceneResponse]])
def list_scenes(
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    scenes = svc.list_scenes(current_user.id)
    return ApiResponse(data=scenes)


@router.post("", response_model=ApiResponse[SceneResponse], status_code=status.HTTP_201_CREATED)
def create_scene(
    req: SceneCreate,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    scene = svc.create_scene(current_user.id, req)
    return ApiResponse(data=scene, message="Scene created")


@router.get("/{scene_id}", response_model=ApiResponse[SceneResponse])
def get_scene(
    scene_id: int,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    scene = svc.get_scene(scene_id, current_user.id)
    if not scene:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene not found")
    return ApiResponse(data=scene)


@router.put("/{scene_id}", response_model=ApiResponse[SceneResponse])
def update_scene(
    scene_id: int,
    req: SceneUpdate,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    scene = svc.update_scene(scene_id, current_user.id, req)
    if not scene:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene not found")
    return ApiResponse(data=scene, message="Scene updated")


@router.delete("/{scene_id}", response_model=ApiResponse[None])
def delete_scene(
    scene_id: int,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    ok = svc.delete_scene(scene_id, current_user.id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene not found")
    return ApiResponse(message="Scene deleted")


@router.post("/{scene_id}/trigger", response_model=ApiResponse)
def trigger_scene(
    scene_id: int,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    result = svc.trigger_scene(scene_id, current_user.id)
    if result is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene not found")
    return ApiResponse(data=result, message="Scene triggered")


@router.post("/{scene_id}/rules", response_model=ApiResponse[SceneRuleResponse], status_code=status.HTTP_201_CREATED)
def add_rule(
    scene_id: int,
    req: SceneRuleCreate,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    rule = svc.add_rule(scene_id, current_user.id, req)
    if rule is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene not found")
    return ApiResponse(data=rule, message="Rule added")


@router.delete("/{scene_id}/rules/{rule_id}", response_model=ApiResponse[None])
def delete_rule(
    scene_id: int,
    rule_id: int,
    svc: SceneService = Depends(get_scene_service),
    current_user: SysUser = Depends(get_current_user),
):
    ok = svc.delete_rule(scene_id, rule_id, current_user.id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene or rule not found")
    return ApiResponse(message="Rule deleted")
