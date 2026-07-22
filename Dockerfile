# 1. Use an official lightweight Python base image
FROM python:3.10-slim

# 2. Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set working directory inside container
WORKDIR /app

# 4. Install OS-level system dependencies required by OpenCV & PostgreSQL
# 'libgl1' replaces the legacy 'libgl1-mesa-glx' package in Debian
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# 5. Copy requirements.txt first
COPY requirements.txt .

# 6. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 7. Copy application code
COPY . .

# 8. Expose port 8000
EXPOSE 8000

# 9. Startup command
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]