# Use official Python slim image
FROM python:3.10-slim

# Prevent creating .pyc files and buffer stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install system deps (if needed)
RUN apt-get update && apt-get install -y --no-install-recommends gcc && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/

RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

# Expose port (optional, for docs)
EXPOSE 5000

# Run via gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
