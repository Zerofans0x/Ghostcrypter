# from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
# from sqlalchemy.sql import func
# from src.database import Base


# class License(Base):
#     __tablename__ = "licenses"

#     id = Column(Integer, primary_key=True, index=True)
#     key = Column(String, unique=True, nullable=False, index=True)
#     builds_quota = Column(Integer, default=50)            # how many builds the key grants
#     duration_days = Column(Integer, default=30)           # how long the license lasts
#     is_active = Column(Boolean, default=True)              # admin can revoke
#     is_used = Column(Boolean, default=False)              # consumed by registration?
#     used_by = Column(Integer, ForeignKey("users.id"), nullable=True)

#     created_at = Column(DateTime(timezone=True), server_default=func.now())



from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Enum
from sqlalchemy.sql import func
from src.database import Base


class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String, unique=True, nullable=False, index=True)
    builds_quota = Column(Integer, default=50)
    duration_days = Column(Integer, default=30)
    is_active = Column(Boolean, default=True)
    is_used = Column(Boolean, default=False)
    used_by = Column(Integer, ForeignKey("users.id"), nullable=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    activated_at = Column(DateTime(timezone=True), nullable=True)
    expires_at = Column(DateTime(timezone=True), nullable=True)
