# Use Python 3.15.3 slim image
FROM python:3.15.3-slim

# Python environment settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Create non-root application user
RUN groupadd --system app \
    && useradd --system --gid app --home-dir /app app \
    && mkdir -p /app/data /app/logs \
    && chown -R app:app /app

# Copy dependencies
COPY --chown=app:app requirements.txt .

# Install dependencies
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY --chown=app:app src ./src

# Run as non-root user
USER app

# Expose application port
EXPOSE 8000

# Start FastAPI application
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]