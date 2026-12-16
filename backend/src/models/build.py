# backend/src/models/build.py
from sqlalchemy import Column, Integer, String, DateTime, Enum, Text, JSON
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
    user_id = Column(Integer, nullable=False)

    # Input
    payload_name = Column(String, nullable=True)
    payload_hash = Column(String, nullable=True)
    payload_s3_key = Column(String, nullable=True)

    # Config
    config_json = Column(JSON, default={})

    # Output
    status = Column(
        Enum(
            BuildStatus.QUEUED, 
            BuildStatus.BUILDING, 
            BuildStatus.SUCCESS,
            BuildStatus.FAILED, 
            BuildStatus.EXPIRED,
            name="build_status"
        ), 
        default=BuildStatus.QUEUED, 
        nullable=False
    )

    progress = Column(Integer, default=0)
    output_s3_key = Column(String, nullable=True)
    output_hash = Column(String, nullable=True)
    download_url = Column(String, nullable=True)

    logs = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)
