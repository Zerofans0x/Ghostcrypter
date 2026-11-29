from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import Preset
from src.api.schemas import PresetCreate, PresetResponse

router = APIRouter()

@router.post("/presets", response_model=PresetResponse)
def save_preset(preset: PresetCreate, db: Session = Depends(get_db)):
    # User ID injection assumed
    user_id = 1
    p = Preset(user_id=user_id, name=preset.name, config_json=preset.config_json)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p
