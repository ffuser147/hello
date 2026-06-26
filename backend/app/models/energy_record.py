from sqlalchemy import BigInteger, Column, DateTime, ForeignKey, Numeric, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class EnergyRecord(Base):
    __tablename__ = "energy_record"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    device_id = Column(BigInteger, ForeignKey("device.id", ondelete="CASCADE"), nullable=False)
    power_usage = Column(Numeric(10, 2), nullable=False, default=0.00)
    recorded_at = Column(DateTime, nullable=False, server_default=func.now())

    device = relationship("Device", back_populates="energy_records")
