import io
import json
import logging
import os
from datetime import timedelta

from celery import shared_task
from src.database import SessionLocal
from src.models import Build, BuildStatus
from src.workers.crypter_engine import engine
from src.utils.s3_client import get_minio_client, get_presigned_url, ensure_bucket
from src.config import Config

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3)
def build_payload(self, build_id: int):
    db = SessionLocal()
    build = db.query(Build).filter(Build.id == build_id).first()
    client = get_minio_client()
    
    try:
        if not build:
            raise Exception("Build not found")
        if not build.payload_s3_key:
            raise Exception("No payload attached to this build")

        # Mark as building
        build.status = BuildStatus.BUILDING
        build.progress = 10
        build.logs = "Fetching payload from storage..."
        db.commit()

        # 1. Download the uploaded payload from MinIO
        resp = client.get_object(Config.BUCKET_UPLOADS, build.payload_s3_key)
        payload_data = resp.read()
        resp.close()
        resp.release_conn()

        build.progress = 30
        build.logs = "Running protection core (Rust engine)..."
        db.commit()

        # 2. Normalize config
        config = build.config_json
        if isinstance(config, str):
            config = json.loads(config)
        if not isinstance(config, dict):
            config = {}

        # 3. Build the artifact
        fmt = config.get("format", "exe")

        if fmt == "exe":
            if not os.path.exists(Config.GHOST_LOADER_PATH):
                raise Exception(
                    f"Loader template not found: {Config.GHOST_LOADER_PATH}. "
                    "Run: cd backend/src/core/ghost_loader && cargo build --release"
                )
            build.logs = "Packing encrypted payload into loader..."
            db.commit()
            artifact, key_hex = engine.build_exe(
                Config.GHOST_LOADER_PATH, payload_data, config
            )
            artifact = bytes(artifact) if isinstance(artifact, list) else artifact
            build.logs = (build.logs or "") + f"\nAES key: {key_hex[:8]}... (embedded in loader)"
        else:
            artifact = engine.process(payload_data, config)

        build.progress = 70
        build.logs = (build.logs or "") + "\nHashing artifact..."
        db.commit()

        # 4. Hash the final artifact
        final_hash = engine.hash(artifact)

        ext_map = {"exe": ".exe", "dll": ".dll", "msi": ".msi", "iso": ".iso",
                   "bat": ".bat", "vbs": ".vbs", "ps1": ".ps1", "js": ".js",
                   "hta": ".hta", "apk": ".apk"}
        ext = ext_map.get(fmt, ".bin")

        # 5. Upload output to MinIO
        ensure_bucket(client, Config.BUCKET_OUTPUTS)
        s3_key = f"builds/{build.id}/ghost_{build.id}{ext}"
        client.put_object(
            bucket_name=Config.BUCKET_OUTPUTS,
            object_name=s3_key,
            data=io.BytesIO(artifact),
            length=len(artifact),
            content_type="application/octet-stream"
        )

        # ✅ Generate presigned URL and store in DB
        download_url = get_presigned_url(client, Config.BUCKET_OUTPUTS, s3_key, expiry_hours=24)
        logger.info(f"🔗 Generated download URL: {download_url}")

        build.status = BuildStatus.SUCCESS
        build.output_s3_key = s3_key
        build.output_hash = final_hash
        build.download_url = download_url  # ✅ Store URL in DB
        build.progress = 100
        build.logs = (build.logs or "") + f"\nBuild complete. SHA256: {final_hash}"
        db.commit()

        logger.info(f"✅ Build {build.id} completed successfully")

    except Exception as e:
        db.rollback()
        build.status = BuildStatus.FAILED
        build.logs = str(e)
        build.progress = 100
        db.commit()
        logger.exception(f"Build {build_id} failed: {e}")
        raise
    finally:
        db.close()
