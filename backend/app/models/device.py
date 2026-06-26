from sqlalchemy import BigInteger, Column, DateTime, ForeignKey, JSON, String, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Device(Base):
    __tablename__ = "device"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    type = Column(String(20), nullable=False)
    room_id = Column(BigInteger, ForeignKey("room.id", ondelete="SET NULL"), nullable=True)
    icon = Column(String(100), nullable=True)
    status = Column(String(20), nullable=False, default="offline")
    power = Column(String(10), nullable=False, default="off")
    attributes = Column(JSON, nullable=True, default=dict)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

    room = relationship("Room", back_populates="devices")
    energy_records = relationship("EnergyRecord", back_populates="device", cascade="all, delete-orphan")
    alert_records = relationship("AlertRecord", back_populates="device", cascade="all, delete-orphan")
