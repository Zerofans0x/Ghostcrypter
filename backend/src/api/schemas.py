# src/api/schemas.py
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Dict, Any
from datetime import datetime


# ==================== Authentication ====================
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    quota_total: int
    quota_used: int
    license_status: str = "active"
    license_days_left: Optional[int] = None

    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=32)
    email: EmailStr
    password: str = Field(min_length=8)
    license_key: str


class LoginRequest(BaseModel):
    username: str
    password: str


class ForgotPasswordRequest(BaseModel):
    username: str


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(min_length=8)


# ==================== Builds ====================
class BuildStartRequest(BaseModel):
    payload_s3_key: str
    payload_name: str
    config_json: Dict[str, Any] = {}


class BuildResponse(BaseModel):
    id: int
    status: str
    progress: int
    logs: str = ""
    download_url: Optional[str] = None
    payload_name: Optional[str] = None
    output_hash: Optional[str] = None
    created_at: Optional[str] = None
    
    class Config:
        from_attributes = True


class FileUploadResponse(BaseModel):
    payload_s3_key: str
    filename: str
    sha256: str


# ==================== Presets ====================
class PresetCreate(BaseModel):
    name: str
    config_json: Dict[str, Any] = {}


class PresetResponse(BaseModel):
    id: int
    user_id: Optional[int] = None
    name: str
    config_json: Dict[str, Any] = {}
    is_public: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PresetListResponse(BaseModel):
    presets: list[PresetResponse]
    total: int


# ==================== Licenses ====================
class LicenseCreate(BaseModel):
    key: str
    builds_quota: int = 50
    duration_days: int = 30


class LicenseResponse(BaseModel):
    id: int
    key: str
    builds_quota: int
    duration_days: int
    is_active: bool = True
    is_used: bool = False
    created_at: Optional[datetime] = None
    used_by: Optional[int] = None
    activated_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class LicenseListResponse(BaseModel):
    licenses: list[LicenseResponse]


# ==================== API Token ====================
class APITokenCreate(BaseModel):
    name: str


class APITokenResponse(BaseModel):
    id: int
    user_id: int
    name: str
    is_active: bool = True
    created_at: datetime
    token_partial: str

    class Config:
        from_attributes = True


class APITokenListResponse(BaseModel):
    tokens: list[APITokenResponse]
