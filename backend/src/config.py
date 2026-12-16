import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # ==================== Database ====================
    # Use POSTGRES_URL for PostgreSQL (your current setup)
    POSTGRES_URL = os.getenv(
        "DATABASE_URL",
        "postgresql://ghostcrypter:ghostpass@localhost:5432/ghostcrypter"
    )
    
    # Also keep SQLALCHEMY_DATABASE_URL as an alias (for compatibility)
    SQLALCHEMY_DATABASE_URL = POSTGRES_URL

    # ==================== JWT Auth ====================
    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY",
        "ghostcrypter-secret-key-change-in-production"
    )
    JWT_ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv(
        "ACCESS_TOKEN_EXPIRE_MINUTES",
        "1440"
    ))  # 24 hours

    # ==================== MinIO / S3 ====================
    MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
    MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
    MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
    MINIO_SECURE = os.getenv("MINIO_SECURE", "false").lower() in ("true", "1", "yes")

    # S3 Bucket Names
    BUCKET_UPLOADS = "uploads"
    BUCKET_OUTPUTS = "outputs"
    BUCKET_LOGS = "logs"

    # ==================== Paths ====================
    GHOST_LOADER_PATH = os.getenv(
        "GHOST_LOADER_PATH",
        "backend/src/core/ghost_loader/target/release/ghost_loader.exe"
    )

    # ==================== Celery / Redis ====================
    # In src/config.py, under Celery section:

# Celery / Redis
CELERY_BROKER_URL = os.getenv(
    "CELERY_BROKER_URL",
    "redis://localhost:6379/0"
)
CELERY_RESULT_BACKEND = os.getenv(
    "CELERY_RESULT_BACKEND",
    "redis://localhost:6379/0"
)

# Alias for Celery app (optional, but supports existing code)
REDIS_URL = os.getenv("REDIS_URL", CELERY_BROKER_URL)

    # ==================== CORS ====================
    CORS_ORIGINS = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173"
    ).split(",")

    # ==================== Security ====================
    BCrypt_LOG_ROUNDS = 12
    MAX_UPLOAD_SIZE_MB = 50
    BUILDS_EXPIRE_HOURS = 24
