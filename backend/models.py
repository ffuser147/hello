from sqlalchemy import Column, Integer, String, Boolean, DateTime
from .database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "sys_user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(100))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class Room(Base):
    __tablename__ = "room"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    icon = Column(String(50))
    user_id = Column(Integer)
    sort_order = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)


class Device(Base):
    __tablename__ = "device"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    type = Column(String(20))
    room_id = Column(Integer)
    icon = Column(String(50))
    status = Column(String(10))
    power = Column(String(5))
    attributes = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)