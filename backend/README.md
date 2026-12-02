# GhostCrypter

Payload protection platform. Upload a payload, pick your bypasses and output
format, and the platform returns a protected, hashed artifact through an async
build queue.

**Stack:** FastAPI (Python 3.12) · React 18 + Vite + Tailwind · Rust core (PyO3/maturin)
· PostgreSQL · Redis (Celery) · MinIO (S3-compatible storage)

---

## Project Structure

```
Ghostcrypter/
├── backend/
│   ├── scripts/
│   │   └── create_license.py     # Admin tool: mint license keys
│   ├── src/
│   │   ├── api/routes/          # FastAPI routes (auth, builds, presets)
│   │   ├── api/schemas.py       # Pydantic request/response models
│   │   ├── core/ghost_crypto/   # Rust crate (the protection engine)
│   │   ├── models/              # SQLAlchemy models (User, Build, License, Preset)
│   │   ├── utils/               # JWT/passwords, MinIO client
│   │   ├── workers/             # Celery app, tasks, Rust bridge (crypter_engine.py)
│   │   ├── config.py            # Env-driven settings
│   │   ├── database.py
│   │   └── main.py
│   ├── requirements.txt
│   └── build-rust.ps1           # One-shot Rust rebuild + wheel install
├── frontend/                    # React app (Vite dev server)
└── tests/
```

---

## Prerequisites (Windows, manual setup — no Docker)

| Component | Version | Notes |
|---|---|---|
| Python | **3.12** (64-bit) | Use `py -3.12` when creating the venv. Do NOT use 3.13/3.15 — the pinned PyO3 build pins to 3.12 |
| Rust | latest stable via rustup | `cargo --version` to confirm |
| Node.js | 20+ LTS | `node -v` |
| PostgreSQL | 15+ | Create db `ghostdb`, user per .env |
| Redis | any | Memurai (native Windows) or Redis in WSL |
| MinIO | latest | `minio.exe server C:\minio\data --console-address ":9001"` |

> **Postgres 15+ note:** after creating the database and user, run once as superuser:
> `ALTER DATABASE ghostdb OWNER TO <user>; ALTER SCHEMA public OWNER TO <user>;`
> Otherwise table creation fails with `permission denied for schema public`.

---

## First-time Setup

### 1. Backend venv

```powershell
cd backend
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Build the Rust core

The Rust engine is built with maturin and installed into the venv as a
Python module (`ghost_crypto`).

```powershell
.\build-rust.ps1   # builds wheel against venv Python + installs + verifies import
```

Or manually:

```powershell
cd src\core\ghost_crypto
maturin build --release -i ..\..\..\..\venv\Scripts\python.exe
..\..\..\..\venv\Scripts\python.exe -m pip install --force-reinstall (Get-Item .\target\wheels\*.whl).FullName
```

> Always pass `-i <venv python>` or use the script. If a system Python of an
> unsupported version is first on PATH, the build fails with
> `PyO3's maximum supported version`.

### 3. Environment

`backend/.env`:

```
SECRET_KEY=<long random value — python -c "import secrets;print(secrets.token_hex(32))">
POSTGRES_URL=postgresql://ghost:ghost@localhost:5432/ghostdb
REDIS_URL=redis://localhost:6379/0
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
```

Tables are created automatically on API startup.

### 4. Frontend

```powershell
cd frontend
npm install
```

---

## Daily Run Order (4 terminals)

```powershell
# 0. Make sure Postgres, Redis, and MinIO are running first!

# Terminal 1 — API
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn src.main:app --reload --port 8000

# Terminal 2 — Celery worker (Windows requires --pool=solo)
cd backend
.\venv\Scripts\Activate.ps1
celery -A src.workers.celery_app:app worker -l info -E --pool=solo

# Terminal 3 — Frontend
cd frontend
npm run dev
```
$env:MINIO_ROOT_USER = "minioadmin"
$env:MINIO_ROOT_PASSWORD = "minioadmin"
& "C:\minio\minio.exe" server C:\minio\data --console-address ":9001"


Open http://localhost:5173 · API docs: http://localhost:8000/docs ·
MinIO console: http://localhost:9001

---

## Admin: Minting a License Key

Registration requires a valid license key. Mint one per customer:

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -m scripts.create_license --builds 100 --days 30
# → GHOST-XXXX-XXXX  (single-use; binds to the first account that registers it)
```

# 1. Clean old build
cd C:\development\startups\Ghostcrypter\backend\src\core\ghost_crypto

# 2. Force correct Python interpreter (3.12 from venv)
$env:PYO3_PYTHON = "C:\development\startups\Ghostcrypter\backend\venv\Scripts\python.exe"

# 3. Rebuild
maturin build --release

# 4. Wait for it to finish and see success message
# 5. Install the wheel (path must be exact)
C:\development\startups\Ghostcrypter\backend\venv\Scripts\python.exe -m pip install --force-reinstall target\wheels\ghost_crypto-1.0.0-cp312-cp312-win_amd64.whl

# 6. Verify import works
C:\development\startups\Ghostcrypter\backend\venv\Scripts\python.exe -c "import ghost_crypto; print('✅ Success')"



zerofans94@gmail.com
Atomphysics@124
zerofans
---

## User Flow

1. Register at `/register` with username, email, password, license key
2. Auto-signed-in, landed on `/builder`
3. Upload payload (.exe / .dll / shellcode / .bin)
4. Choose bypass options (AMSI, ETW, SmartScreen, Chrome, UAC, SYSTEM, …)
   and output format (EXE, MSI, BAT, VBS, PS1, JS, HTA, ISO, APK)
5. Build → live progress polling → download link (artifact kept 24h)

Password reset: `/forgot-password` (dev mode shows the token on screen;
wire it to email in `auth.py` — marked `dev_token` — before production).

---

## Troubleshooting

| Symptom | Cause / Fix |
|---|---|
| Worker: `Error 10061 ... 6379` | Redis not running — start Memurai/WSL redis |
| `PyO3's maximum supported version` at build | Build picked wrong Python — use `build-rust.ps1` or pass `-i` |
| `redis transport requires redis-py 6.1.0` | `pip install "redis>=6.1.0"` |
| `ModuleNotFoundError: packaging` | `pip install packaging` |
| `permission denied for schema public` | Apply the Postgres `ALTER ... OWNER TO` statements above |
| Browser 500 + weird CORS error | Read the traceback in the **uvicorn terminal** — browser consoles only echo |
| Worker banner but tasks stuck `queued` | Worker not running, or started without `--pool=solo` on Windows |
| Builds hang mid-progress | Check the **Celery terminal** for the task traceback |

---

## Status & Roadmap

Done: auth + licenses, payload upload, build queue, Rust core (AES-256,
bypass stubs, multi-format packaging), 24h artifact retention, password reset.

In progress per module: real x64 loader stub (make artifacts self-executing
PEs rather than encrypted carriers), Defender verification scan on
finished artifacts, native AMSI/ETW patching in loader, presets UI.

Roadmap: signed-package delivery (ZIP/CAB sideloading), silent MSI builder,
build history page, Telegram notifications, 2FA, REST API tokens.
