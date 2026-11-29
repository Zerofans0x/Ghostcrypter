# FROM python:3.11-slim

# WORKDIR /app

# # Install C++ build tools for psycopg2
# RUN apt-get update && apt-get install -y \
#     build-essential \
#     python3-dev \
#     libpq-dev \
#     && rm -rf /var/lib/apt/lists/*

# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# COPY . .

# CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]


FROM rust:1.75 as builder

WORKDIR /app
COPY src/core/ghost_crypto ./src/core/ghost_crypto
WORKDIR /app/src/core/ghost_crypto
RUN cargo build --release

FROM python:3.11-slim

WORKDIR /app

# Copy Rust lib
COPY --from=builder /app/src/core/ghost_crypto/target/release/libghost_crypto.so src/core/ghost_crypto/target/release/

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
