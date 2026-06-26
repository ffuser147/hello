from sqlalchemy import BigInteger, Boolean, Column, DateTime, ForeignKey, JSON, SmallInteger, String, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Scene(Base):
    __tablename__ = "scene"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    icon = Column(String(100), nullable=True)
    user_id = Column(BigInteger, ForeignKey("sys_user.id", ondelete="CASCADE"), nullable=False)
    is_auto = Column(Boolean, default=False)
    status = Column(SmallInteger, default=1)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

    user = relationship("SysUser", back_populates="scenes")
    rules = relationship("SceneRule", back_populates="scene", cascade="all, delete-orphan")


class SceneRule(Base):
    __tablename__ = "scene_rule"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    scene_id = Column(BigInteger, ForeignKey("scene.id", ondelete="CASCADE"), nullable=False)
    trigger_type = Column(String(20), nullable=False)
    trigger_condition = Column(JSON, nullable=True, default=dict)
    actions = Column(JSON, nullable=True, default=dict)

    scene = relationship("Scene", back_populates="rules")
