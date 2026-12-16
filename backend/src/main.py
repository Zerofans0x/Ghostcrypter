# backend/src/main.py
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.database import engine, Base
from src.models import User, Build, Preset, License, APIToken
from src.api.routes import auth, builds, presets
from src.config import Config

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("uvicorn")

def startup_db():
    try:
        Base.metadata.create_all(bind=engine)
        log.info("✅ Database tables created/verified")
    except Exception as e:
        log.warning(f"⚠️ Database init: {e}")

app = FastAPI(
    title="GhostCrypter API",
    version="1.0.0",
    description="Rust-based payload encryption platform",
)

@app.on_event("startup")
async def startup_event():
    startup_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_origin_regex=".*",
)

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(builds.router, prefix="/api/v1/build", tags=["Builds"])
app.include_router(presets.router, prefix="/api/v1/presets", tags=["Presets"])

@app.get("/")
def read_root():
    return {"message": "GhostCrypter API Online ✅", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
