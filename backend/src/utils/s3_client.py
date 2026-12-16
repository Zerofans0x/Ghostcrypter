from datetime import timedelta
from minio import Minio
from minio.error import S3Error
from src.config import Config


def get_minio_client():
    """Initialize MinIO client from config."""
    return Minio(
        Config.MINIO_ENDPOINT,
        access_key=Config.MINIO_ACCESS_KEY,
        secret_key=Config.MINIO_SECRET_KEY,
        secure=Config.MINIO_SECURE
    )


def get_presigned_url(client: Minio, bucket_name: str, object_name: str, expiry_hours: int = 24) -> str:
    """
    Generate MinIO presigned download URL.
    Default: 24 hours expiry.
    """
    try:
        url = client.presigned_get_object(
            bucket_name,
            object_name,
            expires=timedelta(hours=expiry_hours)
        )
        # Ensure URL is absolute (add scheme if missing)
        if not url.startswith("http://") and not url.startswith("https://"):
            scheme = "https" if Config.MINIO_SECURE else "http"
            url = f"{scheme}://{Config.MINIO_ENDPOINT}{url}"
        return url
    except S3Error as e:
        print(f"❌ S3Error generating URL: {e}")
        return None
    except Exception as e:
        print(f"❌ Unexpected error generating URL: {e}")
        return None


def ensure_bucket(client, bucket_name: str):
    """Create MinIO bucket if it doesn't exist (idempotent)."""
    try:
        if not client.bucket_exists(bucket_name):
            client.make_bucket(bucket_name)
    except Exception:
        pass
