
# Base Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Prevent Python from creating bytecode
ENV PYTHONDONTWRITEBYTECODE=1

# Display logs immediately
ENV PYTHONUNBUFFERED=1

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app/ ./app/

# Create persistent data directory
RUN mkdir -p /app/data

# Configure SQLite database location
ENV UPTIMEDOC_DB=/app/data/uptimedoc.db

# Expose application port
EXPOSE 8000

# Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

