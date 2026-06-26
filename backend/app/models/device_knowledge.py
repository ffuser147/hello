from sqlalchemy import BigInteger, Column, DateTime, String, Text, func

from app.core.database import Base


class DeviceKnowledge(Base):
    __tablename__ = "device_knowledge"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    device_type = Column(String(50), nullable=False)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=True)
    embedding_id = Column(String(100), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
