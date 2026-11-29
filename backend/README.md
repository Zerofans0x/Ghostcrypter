# GhostCrypter

A high-performance, cloud-native crypter platform for payload protection.

## Features
- **One-Click Protection:** Full encryption and anti-analysis suite.
- **Live Queue:** Async builds with real-time progress.
- **Capability Core:** UAC Bypass, AMSI Kill, Syscall resolution built-in.
- **Team Workspace:** Presets, History, Quotas.

---

## Architecture

```mermaid
graph TD
    Client[React Frontend] -->|HTTPS| Nginx[Nginx LB]
    Nginx -->|API| Backend[FastAPI Worker]
    Backend -->|Queue| Redis[Redis Broker]
    Backend -->|RW| DB[(PostgreSQL)]
    Backend -->|Upload/Download| Storage[MinIO S3]
    Worker[Celery Worker] -->|Fetch Job| Redis
    Worker -->|Read/Write| DB
    Worker -->|Read/Write| Storage
