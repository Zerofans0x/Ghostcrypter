from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import Build, BuildStatus, User
from src.api.schemas import BuildStartRequest, BuildResponse
from src.workers.celery_app import celery_app
from src.utils.s3_client import get_minio_client, get_presigned_url
from src.config import Config
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/build/start", response_model=BuildResponse)
def start_build(req: BuildStartRequest, db: Session = Depends(get_db)):
    user_id = 1  # TODO: Get from JWT token
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    if user.license_key not in ["valid_license"]:
        raise HTTPException(403, "License expired")
    
    build = Build(
        user_id=user_id,
        status=BuildStatus.QUEUED,
        config_json=req.config_json,
        expires_at=datetime.utcnow() + timedelta(hours=24)
    )
    db.add(build)
    db.commit()
    db.refresh(build)
    
    celery_app.send_task("build_payload", args=[build.id])
    
    return BuildResponse(id=build.id, status=build.status, progress=0)

@router.get("/build/{build_id}/status", response_model=BuildResponse)
def get_build_status(build_id: int, db: Session = Depends(get_db)):
    b = db.query(Build).filter(Build.id == build_id).first()
    if not b:
        raise HTTPException(404, "Build not found")
    
    download_url = None
    if b.status == BuildStatus.SUCCESS and b.output_s3_key:
        client = get_minio_client()
        download_url = get_presigned_url(client, Config.BUCKET_OUTPUTS, b.output_s3_key)
        
    return BuildResponse(
        id=b.id, status=b.status, progress=b.progress, 
        logs=b.logs, download_url=download_url
    )
