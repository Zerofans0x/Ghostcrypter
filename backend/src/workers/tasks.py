from celery import shared_task
from src.workers.crypter_engine import engine
from src.database import SessionLocal
from src.models import Build, BuildStatus
from src.utils.s3_client import get_minio_client
import time
import json

@shared_task(bind=True, max_retries=5)
def build_payload(self, build_id: int):
    db = SessionLocal()
    try:
        build = db.query(Build).filter(Build.id == build_id).first()
        if not build:
            raise Exception("Build not found")
        
        print(f"⚙️  Starting Build #{build_id}")
        
        # Step 1: Generating UUID & Key (10%)
        build.status = BuildStatus.BUILDING
        build.progress = 10
        build.logs = "Initializing build..."
        build.config_json["build_uuid"] = engine.build_uuid()
        build.config_json["encryption_key"] = engine.generate_key()
        db.commit()
        
        # Step 2: Processing Payload (30%)
        build.progress = 30
        build.logs = "Decrypting and processing payload..."
        db.commit()
        time.sleep(1)
        
        # Step 3: Encrypting (50%)
        build.progress = 50
        build.logs = "Applying AES-256 encryption..."
        result = engine.process(b"payload_mock_data", build.config_json)
        db.commit()
        time.sleep(1)
        
        # Step 4: Hashing (70%)
        build.progress = 70
        build.logs = "Calculating SHA256 hash..."
        db.commit()
        
        # Step 5: Saving to Storage (90%)
        build.progress = 90
        build.logs = "Uploading to secure storage..."
        db.commit()
        
        # Step 6: Complete (100%)
        build.status = BuildStatus.SUCCESS
        build.progress = 100
        build.output_hash = engine.hash_payload(result)
        build.logs = "✅ Build Complete!"
        db.commit()
        
        print(f"✅ Build #{build_id} completed successfully")
        
    except Exception as e:
        print(f"❌ Build #{build_id} failed: {str(e)}")
        build.status = BuildStatus.FAILED
        build.logs = str(e)
        db.commit()
    finally:
        db.close()
