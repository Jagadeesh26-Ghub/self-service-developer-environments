FROM python:3.12-slim

WORKDIR /app

# Install application dependencies
COPY app/requirements.txt requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app/ .

# Application configuration
ENV PYTHONUNBUFFERED=1
ENV PORT=5000

EXPOSE 5000

# Start Flask application
CMD ["python", "main.py"]
