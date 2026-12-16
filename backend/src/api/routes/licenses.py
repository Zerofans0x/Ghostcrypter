# backend/src/api/routes/licenses.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from src.database import get_db
from src.models import License, User
from src.api.schemas import LicenseCreate, LicenseResponse, LicenseListResponse
from src.utils.auth import get_current_user

router = APIRouter()


@router.get("/licenses", response_model=LicenseListResponse)
def list_licenses(
    skip: int = 0,
    limit: int = 100,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    licenses = db.query(License).order_by(License.created_at.desc()).offset(skip).limit(limit).all()
    return {"licenses": licenses, "total": len(licenses)}


@router.get("/licenses/{license_key}", response_model=LicenseResponse)
def get_license(
    license_key: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    lic = db.query(License).filter(License.key == license_key).first()
    if not lic:
        raise HTTPException(404, "License not found")
    return lic


@router.post("/licenses", response_model=LicenseResponse)
def create_license(
    license_data: LicenseCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Check if key already exists
    existing = db.query(License).filter(License.key == license_data.key).first()
    if existing:
        raise HTTPException(400, "License key already exists")
    
    new_license = License(
        key=license_data.key,
        builds_quota=license_data.builds_quota,
        duration_days=license_data.duration_days,
        is_active=True,
        is_used=False
    )
    db.add(new_license)
    db.commit()
    db.refresh(new_license)
    return new_license


@router.delete("/licenses/{license_id}")
def deactivate_license(
    license_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    lic = db.query(License).filter(License.id == license_id).first()
    if not lic:
        raise HTTPException(404, "License not found")
    
    lic.is_active = False
    db.commit()
    return {"detail": "License deactivated", "license_key": lic.key}
