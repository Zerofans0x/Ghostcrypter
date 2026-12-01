import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")   # backend/.env


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")   # now actually read from .env

    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

    # DB
    POSTGRES_URL = os.getenv("POSTGRES_URL", "postgresql://ghost:admin@localhost:5432/ghostdb")

    # Redis
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # MinIO
    MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
    MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
    MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
    MINIO_SECURE = os.getenv("MINIO_SECURE", "false").lower() == "true"

    # Buckets
    BUCKET_UPLOADS = "uploads"
    BUCKET_OUTPUTS = "outputs"

    # Loader template (config.py lives in backend/src, so parent = backend/src)
    GHOST_LOADER_PATH = os.getenv(
        "GHOST_LOADER_PATH",
        str(Path(__file__).resolve().parent / "core" / "ghost_loader" / "target" / "release" / "ghost_loader.exe"),
    )
