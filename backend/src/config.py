# src/config.py
import os
from pathlib import Path

base_dir = Path(__file__).parent.parent  # resolves to backend/

class Config:
    # SECURITY - MUST BE SET
    # Using a fallback ONLY for development; use a strong random string in production
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me-in-env")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

    # DB
    POSTGRES_URL = os.getenv("POSTGRES_URL", "postgresql://ghost:admin@localhost:5432/ghostdb")

    # Redis
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # MinIO - Added defaults to prevent None issues
    MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
    MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
    MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
    MINIO_SECURE = os.getenv("MINIO_SECURE", "false").lower() == "true"

    # Buckets
    BUCKET_UPLOADS = "uploads"
    BUCKET_OUTPUTS = "outputs"

    # Loader Path
GHOST_LOADER_PATH = os.getenv(
        "GHOST_LOADER_PATH",
        str(Path(__file__).resolve().parent          # backend/src
            / "core" / "ghost_loader"
            / "target" / "release" / "ghost_loader.exe"),
    )
