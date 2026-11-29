GhostCrypter

A high-performance, cloud-native crypter platform for payload protection.

Features

One-Click Protection: Full encryption and anti-analysis suite.

Live Queue: Async builds with real-time progress.

Capability Core: UAC Bypass, AMSI Kill, Syscall resolution built-in.

Team Workspace: Presets, History, Quotas.

Architecture

graph TD
    Client[React Frontend] -->|HTTPS| Nginx[Nginx LB]
    Nginx -->|API| Backend[FastAPI Worker]
    Backend -->|Queue| Redis[Redis Broker]
    Backend -->|RW| DB[(PostgreSQL)]
    Backend -->|Upload/Download| Storage[MinIO S3]
    Worker[Celery Worker] -->|Fetch Job| Redis
    Worker -->|Read/Write| DB
    Worker -->|Read/Write| Storage


Local Setup (Native Windows)

Prerequisites

Python 3.12+ (64-bit): Recommended over newer minor releases (such as Python 3.15) so pinned packages (psycopg2-binary, asyncpg) resolve prebuilt wheels without requiring MSVC C++ build tools. Install from python.org with the py launcher enabled.

Node.js 20+ LTS: Install from nodejs.org (node -v, npm -v).

Rust Toolchain: Install via rustup (rustc --version, cargo --version).

Database & Queue: PostgreSQL and Redis (or SQLite sqlite:///./ghost.db in backend/src/config.py and local/in-memory fallbacks for quick local testing).

1. Backend Setup (FastAPI)

cd backend
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt


If you use Python 3.15+ without MSVC Build Tools and hit wheel build errors on psycopg2-binary or asyncpg, switch venv to Python 3.12 (py -3.12 -m venv venv) or update requirements.txt to compatible wheels/drivers.

Run the API server from backend/src with the virtual environment active:

cd src
uvicorn main:app --reload --host 0.0.0.0 --port 8000


2. Frontend Setup (React)

Open a new terminal in the project root:

cd frontend
npm install
npm run dev


Open http://localhost:5173 in your browser once the frontend and backend servers are running.

Docker Compose Setup

Note: On older Windows 11 builds (such as 10.0.21996.1), Docker Desktop / WSL 2 --import-in-place may fail with HCS_E_INVALID_JSON. Use the native setup above or run Docker inside a Linux VM / updated Windows build.

version: '3.8'

services:
  api:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    volumes:
      - ./backend/src:/app/src
    environment:
      - DB_TYPE=sqlite
      - SECRET_KEY=GhostSecret123
    depends_on:
      - redis
    command: uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

  worker:
    build:
      context: ./backend
      dockerfile: Dockerfile
    volumes:
      - ./backend/src:/app/src
    environment:
      - DB_TYPE=sqlite
    depends_on:
      - redis
    command: celery -A src.workers.celery_app:app worker -l info

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  minio:
    image: minio/minio
    ports:
      - "9000:9000"
      - "9001:9001"
    environment:
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minio123
    command: server /data --console-address ":9001"
    volumes:
      - minio_data:/data

  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    depends_on:
      - api

volumes:
  minio_data: {}



backend 
.\venv\Scripts\Activate.ps1
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000