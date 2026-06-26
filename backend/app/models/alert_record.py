from sqlalchemy import BigInteger, Boolean, Column, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class AlertRecord(Base):
    __tablename__ = "alert_record"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    device_id = Column(BigInteger, ForeignKey("device.id", ondelete="SET NULL"), nullable=True)
    type = Column(String(50), nullable=False)
    message = Column(Text, nullable=False)
    level = Column(String(20), nullable=False, default="info")
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    device = relationship("Device", back_populates="alert_records")
