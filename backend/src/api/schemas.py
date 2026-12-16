# from pydantic import BaseModel, EmailStr, Field
# from typing import Optional, Dict, Any
# from datetime import datetime


# # ---------- Auth ----------

# class UserResponse(BaseModel):
#     id: int
#     username: str
#     email: str
#     quota_total: int
#     quota_used: int
#     license_status: str = "active"
#     license_days_left: Optional[int] = None

#     class Config:
#         from_attributes = True


# class AuthResponse(BaseModel):
#     access_token: str
#     token_type: str = "bearer"
#     user: UserResponse


# class RegisterRequest(BaseModel):
#     username: str = Field(min_length=3, max_length=32)
#     email: EmailStr
#     password: str = Field(min_length=8)
#     license_key: str


# class LoginRequest(BaseModel):
#     username: str
#     password: str

# class ForgotPasswordRequest(BaseModel):
#     username: str   # or email — keeps it simple for MVP


# class ResetPasswordRequest(BaseModel):
#     token: str
#     new_password: str = Field(min_length=8)


# # ---------- Builds ----------

# class BuildStartRequest(BaseModel):
#     preset_id: Optional[int] = None
#     config_json: Dict[str, Any]
#     payload_url: Optional[str] = None
#     payload_s3_key: Optional[str] = None
#     payload_name: Optional[str] = None


# class BuildResponse(BaseModel):
#     id: int
#     status: str
#     progress: int
#     logs: Optional[str] = None
#     download_url: Optional[str] = None

#     class Config:
#         from_attributes = True


# # ---------- Presets ----------

# class PresetCreate(BaseModel):
#     name: str
#     config_json: Dict[str, Any]


# class PresetResponse(BaseModel):
#     id: int
#     name: str
#     created_at: datetime

#     class Config:
#         from_attributes = True



from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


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
