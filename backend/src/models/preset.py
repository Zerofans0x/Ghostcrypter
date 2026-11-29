from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from src.database import Base

class Preset(Base):
    __tablename__ = "presets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    name = Column(String)
    config_json = Column(JSON) # Using JSON type for compatibility with JSON
    created_at = Column(DateTime(timezone=True), server_default=func.now())
