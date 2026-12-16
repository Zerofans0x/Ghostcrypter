import secrets
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.database import get_db
from src.models import User, License
from src.api.schemas import (
    RegisterRequest, 
    LoginRequest, 
    AuthResponse, 
    UserResponse,
    ForgotPasswordRequest,
    ResetPasswordRequest,
)
from src.utils.auth import (
    create_access_token, 
    verify_password, 
    get_password_hash, 
    get_current_user,
)

router = APIRouter()
RESET_TOKEN_MINUTES = 30


# ==================== Password Reset ====================

@router.post("/forgot-password")
def forgot_password(req: ForgotPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == req.username).first()

    if not user:
        return {"detail": "If that account exists, a reset token has been issued."}

    raw_token = secrets.token_urlsafe(32)
    user.reset_token = get_password_hash(raw_token)
    user.reset_token_expires = datetime.utcnow() + timedelta(minutes=RESET_TOKEN_MINUTES)
    db.commit()

    return {
        "detail": "Reset token issued (valid 30 minutes).",
        "dev_token": raw_token,
    }


@router.post("/reset-password")
def reset_password(req: ResetPasswordRequest, db: Session = Depends(get_db)):
    candidates = db.query(User).filter(User.reset_token.isnot(None)).all()

    for u in candidates:
        if u.reset_token_expires and u.reset_token_expires.replace(tzinfo=None) < datetime.utcnow():
            u.reset_token = None
            u.reset_token_expires = None
            db.commit()
            continue

        if verify_password(req.token, u.reset_token):
            u.hashed_password = get_password_hash(req.new_password)
            u.reset_token = None
            u.reset_token_expires = None
            db.commit()
            return {"detail": "Password updated. You can sign in now."}

    raise HTTPException(400, "Invalid or expired token")


# ==================== Helpers ====================

def _days_left(lic: License) -> int:
    if not lic:
        return 0
    
    # For NEW/UNUSED licenses: check from created_at
    if not lic.activated_at:
        created = lic.created_at.replace(tzinfo=None)
        elapsed = datetime.utcnow() - created
        return max(0, lic.duration_days - elapsed.days)
    
    # For ACTIVE/USED licenses: check from activated_at
    activated = lic.activated_at.replace(tzinfo=None)
    elapsed = datetime.utcnow() - activated
    return max(0, lic.duration_days - elapsed.days)


def _user_response(user: User, lic: License = None) -> UserResponse:
    """Build UserResponse model with license status."""
    return UserResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        quota_total=user.quota_total,
        quota_used=user.quota_used,
        license_status="active" if lic and lic.is_active and _days_left(lic) > 0 else "expired",
        license_days_left=_days_left(lic) if lic else 0,
    )


# ==================== Auth Routes ====================

@router.post("/register", response_model=AuthResponse)
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == req.username).first():
        raise HTTPException(400, "Username already taken")
    
    if db.query(User).filter(User.email == req.email).first():
        raise HTTPException(400, "Email already registered")

    license = db.query(License).filter(License.key == req.license_key).first()
    if not license:
        raise HTTPException(400, "Invalid license key")
    if not license.is_active:
        raise HTTPException(403, "License key has been revoked")
    if license.is_used:
        raise HTTPException(403, "License key already used")
    if _days_left(license) <= 0:
        raise HTTPException(403, "License key has expired")

    user = User(
        username=req.username,
        email=req.email,
        hashed_password=get_password_hash(req.password),
        license_key=license.key,
        quota_total=license.builds_quota,
        quota_used=0,
    )
    db.add(user)
    db.flush()

    license.is_used = True
    license.used_by = user.id
    license.activated_at = datetime.utcnow()
    license.expires_at = datetime.utcnow() + timedelta(days=license.duration_days)
    db.commit()
    db.refresh(user)

    token = create_access_token(data={"sub": str(user.id)})
    return AuthResponse(access_token=token, user=_user_response(user, license))


@router.post("/login", response_model=AuthResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == req.username).first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(401, "Incorrect username or password")

    lic = db.query(License).filter(License.used_by == user.id).first()
    if lic and (not lic.is_active or _days_left(lic) <= 0):
        raise HTTPException(403, "License expired or revoked")

    token = create_access_token(data={"sub": str(user.id)})
    return AuthResponse(access_token=token, user=_user_response(user, lic))


@router.get("/me", response_model=UserResponse)
def me(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    lic = db.query(License).filter(License.used_by == user.id).first()
    return _user_response(user, lic)
