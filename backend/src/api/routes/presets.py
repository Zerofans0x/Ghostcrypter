# backend/src/api/routes/presets.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.database import get_db
from src.models import Preset
from src.api.schemas import PresetCreate, PresetResponse
from src.utils.auth import get_current_user, User

router = APIRouter()


@router.get("/presets")
def list_presets(
    skip: int = 0,
    limit: int = 20,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    presets = db.query(Preset).filter(
        Preset.user_id == user.id
    ).order_by(Preset.created_at.desc()).offset(skip).limit(limit).all()
    
    total = db.query(Preset).filter(Preset.user_id == user.id).count()
    return {"presets": presets, "total": total}


@router.post("/presets", response_model=PresetResponse)
def save_preset(
    preset: PresetCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    p = Preset(
        user_id=user.id,
        name=preset.name,
        config_json=preset.config_json,
        is_public=0
    )
    db.add(p)
    db.commit()
    db.refresh(p)
    return p


@router.get("/presets/{preset_id}", response_model=PresetResponse)
def get_preset(
    preset_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    preset = db.query(Preset).filter(
        Preset.id == preset_id,
        Preset.user_id == user.id
    ).first()
    
    if not preset:
        raise HTTPException(404, "Preset not found")
    
    return preset


@router.delete("/presets/{preset_id}")
def delete_preset(
    preset_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    p = db.query(Preset).filter(
        Preset.id == preset_id,
        Preset.user_id == user.id
    ).first()
    
    if not p:
        raise HTTPException(404, "Preset not found")
    
    db.delete(p)
    db.commit()
    return {"detail": "Preset deleted"}
