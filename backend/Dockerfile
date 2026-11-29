# # FROM python:3.11-slim

# # WORKDIR /app

# # # Install C++ build tools for psycopg2
# # RUN apt-get update && apt-get install -y \
# #     build-essential \
# #     python3-dev \
# #     libpq-dev \
# #     && rm -rf /var/lib/apt/lists/*

# # COPY requirements.txt .
# # RUN pip install --no-cache-dir -r requirements.txt

# # COPY . .

# # CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]


# FROM rust:1.75 as builder

# WORKDIR /app
# COPY src/core/ghost_crypto ./src/core/ghost_crypto
# WORKDIR /app/src/core/ghost_crypto
# RUN cargo build --release

# FROM python:3.11-slim

# WORKDIR /app

# # Copy Rust lib
# COPY --from=builder /app/src/core/ghost_crypto/target/release/libghost_crypto.so src/core/ghost_crypto/target/release/

# # Install Python deps
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# COPY . .

# CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]


# --- STAGE 1: RUST COMPILATION ---
FROM rust:1.75 as builder
WORKDIR /app
# Copy Rust code
COPY src/core/ghost_crypto ./ghost_crypto
WORKDIR /app/ghost_crypto
# Compile to Release (Faster, smaller)
RUN cargo build --release

# --- STAGE 2: PYTHON APP ---
FROM python:3.11-slim

WORKDIR /app

# Install System deps for psycopg2
RUN apt-get update && apt-get install -y libpq-dev gcc build-essential && rm -rf /var/lib/apt/lists/*

# Copy Requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy Source Code
COPY src .
COPY docker-compose.yml . # Just to have context if needed

# Copy Rust Library (Rename to ghost_crypto.so for easy Python import)
COPY --from=builder /app/ghost_crypto/target/release/libghost_crypto.so src/core/ghost_crypto/ghost_crypto.so

# Fix permissions
RUN chmod 755 src/core/ghost_crypto/ghost_crypto.so

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
