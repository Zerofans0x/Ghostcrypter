# from celery import shared_task
# from src.database import SessionLocal
# from src.models import Build, BuildStatus
# from src.utils.s3_client import get_minio_client, upload_file, download_file
# from src.config import Config
# from src.core.build_pipeline import run_crypter  # Mocked below

# @shared_task(bind=True, max_retries=3)
# def build_payload(self, build_id: int):
#     db = SessionLocal()
#     build = db.query(Build).filter(Build.id == build_id).first()
#     client = get_minio_client()
    
#     try:
#         if not build:
#             raise Exception("Build not found")
            
#         # Simulate Building
#         import time
        
#         # 1. Fetch Payload (Mock: download from uploads bucket)
#         # payload_data = download_file(client, Config.BUCKET_UPLOADS, build.payload_key)
        
#         # 2. Run Crypter Engine
#         print(f"Starting Build {build_id}")
#         build.status = BuildStatus.BUILDING
#         build.progress = 10
#         db.commit()
        
#         # Simulate processing time
#         for i in range(1, 100, 20):
#             build.progress = i
#             build.logs = f"Encrypting sections... ({i}%)"
#             db.commit()
#             time.sleep(1)
            
#         # 3. Generate Artifact (Mock)
#         output_buffer = b"MOCK_ENCRYPTED_BINARY_DATA"
        
#         # 4. Upload to Outputs Bucket
#         s3_path = f"builds/{build_id}/ghost_{build.id}.exe"
#         upload_file(client, Config.BUCKET_OUTPUTS, s3_path, output_buffer, len(output_buffer), "application/octet-stream")
        
#         build.status = BuildStatus.SUCCESS
#         build.output_s3_key = s3_path
#         build.progress = 100
#         build.logs += "\nBuild Complete."
#         db.commit()
        
#     except Exception as exc:
#         build.status = BuildStatus.FAILED
#         build.logs = str(exc)
#         db.commit()
#         raise self.retry(exc=exc, countdown=60)
#     finally:
#         db.close()


# from celery import shared_task
# from src.workers.crypter_engine import crypter
# import tempfile
# import os

# @shared_task(bind=True, max_retries=3)
# def build_payload(self, build_id):
#     from src.database import SessionLocal
#     from src.models import Build, BuildStatus
#     from src.utils.s3_client import get_minio_client
    
#     db = SessionLocal()
#     build = db.query(Build).filter(Build.id == build_id).first()
    
#     try:
#         # 1. Generate UUID and Key
#         build.config_json["build_uuid"] = crypter.build_uuid()
#         build.config_json["encryption_key"] = crypter.generate_key()
#         db.commit()
        
#         # 2. Download Payload
#         client = get_minio_client()
#         payload_data = client.get_object("uploads", build.payload_s3_key)
        
#         # 3. Apply Bypasses
#         payload_data = crypter.apply_bypasses(payload_data, build.config_json)
        
#         # 4. Encrypt
#         key_hex = build.config_json["encryption_key"]
#         encrypted_data = crypter.encrypt(payload_data, key_hex)
        
#         # 5. Hash
#         build.output_hash = crypter.hash_payload(encrypted_data)
        
#         # 6. Pack Based on Format
#         if "format" in build.config_json:
#             fmt = build.config_json["format"]
#             if fmt == "msi":
#                 final_data = crypter.convert_to_msi(encrypted_data, None)
#             elif fmt == "bat":
#                 final_data = crypter.convert_to_script(encrypted_data, "bat", None).encode()
#             elif fmt == "iso":
#                 final_data = crypter.convert_to_iso(encrypted_data)
#             else:
#                 final_data = encrypted_data
        
#         # 7. Upload to MinIO
#         s3_path = f"builds/{build_id}/ghost_{build.id}.exe"
#         client.put_object("outputs", s3_path, final_data, len(final_data))
        
#         build.status = BuildStatus.SUCCESS
#         build.output_s3_key = s3_path
#         build.progress = 100
#         db.commit()
        
#     except Exception as exc:
#         build.status = BuildStatus.FAILED
#         build.logs = str(exc)
#         db.commit()
#         raise self.retry(exc=exc, countdown=60)
#     finally:
#         db.close()


from celery import shared_task
from src.workers.crypter_engine import engine
from src.database import SessionLocal
from src.models import Build, BuildStatus
from src.utils.s3_client import get_minio_client, get_minio_client
import time

@shared_task(bind=True, max_retries=5)
def build_payload(self, build_id: int):
    db = SessionLocal()
    build = db.query(Build).filter(Build.id == build_id).first()
    try:
        build.status = BuildStatus.BUILDING
        build.progress = 10
        db.commit()

        client = get_minio_client()
        payload_data = client.get_object("uploads", build.payload_s3_key).data
        key_hex = engine.init_build()[1]
        
        # 1. Run Core Logic
        build.progress = 30
        result = engine.process(payload_data, build.config_json)
        
        # 2. Hash Result
        final_hash = engine.hash(result)
        
        # 3. Upload Output
        s3_key = f"builds/{build.id}/ghost_{build.id}.bin"
        client.put_object("outputs", s3_key, result, len(result))
        
        # 4. Finalize DB
        build.status = BuildStatus.SUCCESS
        build.output_s3_key = s3_key
        build.output_hash = final_hash
        build.progress = 100
        db.commit()
        
    except Exception as e:
        build.status = BuildStatus.FAILED
        build.logs = str(e)
        db.commit()
        raise self.retry(exc=e, countdown=60)
    finally:
        db.close()
