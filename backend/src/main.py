from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from src.database import engine, Base
from src.api.routes import auth, builds, presets
import logging

# Create DB tables (silent on first run)
try:
    Base.metadata.create_all(bind=engine)
    logging.info("✅ Database tables created")
except Exception as e:
    logging.warning(f"⚠️ Database init: {e}")

log = logging.getLogger("uvicorn")
log.setLevel(logging.INFO)

app = FastAPI(title="GhostCrypter API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(builds.router, prefix="/api/v1", tags=["Builds"])
app.include_router(presets.router, prefix="/api/v1", tags=["Presets"])

@app.get("/")
def read_root():
    return {"message": "GhostCrypter API Online ✅"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
