from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.device_knowledge import DeviceKnowledge
from app.schemas.common import ApiResponse

router = APIRouter(prefix="/api/knowledge", tags=["Knowledge"])


@router.get("", response_model=ApiResponse[list])
def list_knowledge(
    device_type: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(DeviceKnowledge)
    if device_type:
        query = query.filter(DeviceKnowledge.device_type == device_type)
    items = query.order_by(DeviceKnowledge.created_at.desc()).all()
    return ApiResponse(data=items)


@router.get("/{knowledge_id}", response_model=ApiResponse)
def get_knowledge(knowledge_id: int, db: Session = Depends(get_db)):
    item = db.query(DeviceKnowledge).filter(DeviceKnowledge.id == knowledge_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Knowledge not found")
    return ApiResponse(data=item)
