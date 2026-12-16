# from sqlalchemy import Column, Integer, String, DateTime, Text, JSON
# from sqlalchemy.sql import func
# from src.database import Base

# class Preset(Base):
#     __tablename__ = "presets"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer)
#     name = Column(String)
#     config_json = Column(JSON)
#     created_at = Column(DateTime(timezone=True), server_default=func.now())



from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from src.database import Base


class Preset(Base):
    __tablename__ = "presets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    name = Column(String, nullable=False)
    config_json = Column(JSON, default={})
    is_public = Column(Integer, default=0)  # 0=private, 1=public
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
