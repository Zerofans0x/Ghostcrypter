from sqlalchemy import Column, Integer, String, DateTime, Enum, Text, LargeBinary, JSON, BigInteger
from sqlalchemy.sql import func
from src.database import Base

class BuildStatus:
    QUEUED = "queued"
    BUILDING = "building"
    SUCCESS = "success"
    FAILED = "failed"
    EXPIRED = "expired"

class Build(Base):
    __tablename__ = "builds"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    
    # Input
    payload_name = Column(String)
    payload_hash = Column(String)
    
    # Config
    config_json = Column(JSON, default={})
    
    # Output
    status = Column(Enum(BuildStatus.QUEUED, BuildStatus.BUILDING, BuildStatus.SUCCESS, 
                         BuildStatus.FAILED, BuildStatus.EXPIRED, name="build_status"),
                    default=BuildStatus.QUEUED)
    progress = Column(Integer, default=0)
    output_s3_key = Column(String)
    output_hash = Column(String)
    
    logs = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime)
