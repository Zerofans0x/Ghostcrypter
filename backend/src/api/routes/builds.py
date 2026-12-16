import hashlib
import io

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import Build, BuildStatus, User
from src.api.schemas import BuildStartRequest, BuildResponse
from src.workers.celery_app import celery_app
from src.utils.s3_client import get_minio_client, get_presigned_url
from src.utils.auth import get_current_user
from src.config import Config
from datetime import datetime, timedelta

router = APIRouter()


@router.post("/build/upload")
def upload_payload(
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
):
    data = file.file.read()
    if not data:
        raise HTTPException(400, "Empty file")

    payload_hash = hashlib.sha256(data).hexdigest()
    s3_key = f"uploads/{user.id}/{payload_hash}"

    client = get_minio_client()
    try:
        if not client.bucket_exists(Config.BUCKET_UPLOADS):
            client.make_bucket(Config.BUCKET_UPLOADS)
    except Exception:
        pass
        
    client.put_object(
        Config.BUCKET_UPLOADS, s3_key, io.BytesIO(data), len(data),
        content_type="application/octet-stream"
    )
    
    return {
        "payload_s3_key": s3_key,
        "filename": file.filename,
        "sha256": payload_hash
    }


@router.post("/build/start", response_model=BuildResponse)
def start_build(
    req: BuildStartRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Quota gate
    if user.quota_used >= user.quota_total:
        raise HTTPException(403, "Build quota exhausted")

    if not req.payload_s3_key:
        raise HTTPException(400, "No payload uploaded")

    build = Build(
        user_id=user.id,
        payload_name=req.payload_name,
        payload_s3_key=req.payload_s3_key,
        status=BuildStatus.QUEUED,
        config_json=req.config_json,
        expires_at=datetime.utcnow() + timedelta(hours=24),
    )
    db.add(build)
    db.commit()
    db.refresh(build)

    # Update user quota
    user.quota_used += 1
    db.commit()

    # Send to Celery
    celery_app.send_task("src.workers.tasks.build_payload", args=[build.id])
    
    return BuildResponse(
        id=build.id,
        status=build.status,
        progress=0,
        logs="Build queued",
        download_url=None
    )


@router.get("/build/{build_id}/status", response_model=BuildResponse)
def get_build_status(
    build_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    b = db.query(Build).filter(
        Build.id == build_id,
        Build.user_id == user.id
    ).first()
    
    if not b:
        raise HTTPException(404, "Build not found")

    # ✅ Use stored URL first, regenerate if expired/missing
    download_url = b.download_url
    if not download_url and b.status == BuildStatus.SUCCESS and b.output_s3_key:
        client = get_minio_client()
        download_url = get_presigned_url(client, Config.BUCKET_OUTPUTS, b.output_s3_key, expiry_hours=24)
    
    return BuildResponse(
        id=b.id,
        status=b.status.value,  # ✅ Use .value for lowercase enum
        progress=b.progress,
        logs=b.logs or "",
        download_url=download_url,
        output_hash=b.output_hash,
    )


@router.get("/builds")
def list_builds(
    skip: int = 0,
    limit: int = 20,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    builds = db.query(Build).filter(
        Build.user_id == user.id
    ).order_by(Build.created_at.desc()).offset(skip).limit(limit).all()
    
    return [
        BuildResponse(
            id=b.id,
            status=b.status.value,
            progress=b.progress,
            logs=b.logs or "",
            download_url=b.download_url,
            payload_name=b.payload_name,
            created_at=b.created_at.isoformat()
        )
        for b in builds
    ]


@router.post("/build/{build_id}/download")
def download_build(
    build_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    b = db.query(Build).filter(
        Build.id == build_id,
        Build.user_id == user.id,
        Build.status == BuildStatus.SUCCESS
    ).first()
    
    if not b:
        raise HTTPException(404, "Build not found or not complete")
    
    if not b.download_url:
        client = get_minio_client()
        b.download_url = get_presigned_url(client, Config.BUCKET_OUTPUTS, b.output_s3_key, expiry_hours=24)
        db.commit()
    
    return {"download_url": b.download_url}
