```dockerfile
# Use Python base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY service/ ./service/

# Create and switch to non-root user
RUN useradd -m -u 1000 theia
USER theia

# Expose application port
EXPOSE 8080

# Start the Account REST API service
CMD ["gunicorn", "--bind=0.0.0.0:8080", "--log-level=info", "service:app"]
```
