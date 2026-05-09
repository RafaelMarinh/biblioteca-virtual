# Dockerfile for Python Backend + IA
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies for FAISS and SQLAlchemy
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    python3-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files
COPY . .

# Ensure the database directory exists
RUN mkdir -p /app/q1_library_api

# Expose API port
EXPOSE 8000

# Entrypoint script to run seed then start API
CMD python seed.py && uvicorn q1_library_api.app.main:app --host 0.0.0.0 --port 8000
