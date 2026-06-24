from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class SysUser(Base):
    __tablename__ = "sys_user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    rooms = relationship("Room", back_populates="user")
    scenes = relationship("Scene", back_populates="user")


class Room(Base):
    __tablename__ = "room"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    icon = Column(String(100))
    user_id = Column(Integer, ForeignKey("sys_user.id"), nullable=False)
    sort_order = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("SysUser", back_populates="rooms")
    devices = relationship("Device", back_populates="room")


class Device(Base):
    __tablename__ = "device"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    type = Column(String(50), nullable=False)  # light/switch/thermostat/sensor/camera/curtain
    room_id = Column(Integer, ForeignKey("room.id"), nullable=False)
    icon = Column(String(100))
    status = Column(String(20), default="offline")  # online/offline
    power = Column(String(20), default="off")  # on/off
    attributes = Column(JSON)  # brightness, temperature, etc.
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    room = relationship("Room", back_populates="devices")
    energy_records = relationship("EnergyRecord", back_populates="device")
    alert_records = relationship("AlertRecord", back_populates="device")


class Scene(Base):
    __tablename__ = "scene"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    icon = Column(String(100))
    user_id = Column(Integer, ForeignKey("sys_user.id"), nullable=False)
    is_auto = Column(Boolean, default=False)
    status = Column(String(20), default="active")  # active/inactive
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("SysUser", back_populates="scenes")
    scene_rules = relationship("SceneRule", back_populates="scene")


class SceneRule(Base):
    __tablename__ = "scene_rule"

    id = Column(Integer, primary_key=True, index=True)
    scene_id = Column(Integer, ForeignKey("scene.id"), nullable=False)
    trigger_type = Column(String(50), nullable=False)  # manual/time/sensor
    trigger_condition = Column(JSON)
    actions = Column(JSON)

    # Relationships
    scene = relationship("Scene", back_populates="scene_rules")


class EnergyRecord(Base):
    __tablename__ = "energy_record"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("device.id"), nullable=False)
    power_usage = Column(Integer)  # in watts
    recorded_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    device = relationship("Device", back_populates="energy_records")


class AlertRecord(Base):
    __tablename__ = "alert_record"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("device.id"), nullable=False)
    type = Column(String(50), nullable=False)
    message = Column(Text, nullable=False)
    level = Column(String(20), default="info")  # info/warning/error
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    device = relationship("Device", back_populates="alert_records")


class DeviceKnowledge(Base):
    __tablename__ = "device_knowledge"

    id = Column(Integer, primary_key=True, index=True)
    device_type = Column(String(50), nullable=False)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    embedding_id = Column(String(100))