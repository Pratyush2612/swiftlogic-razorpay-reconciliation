FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Seed demo data on build (optional; comment out for production)
RUN python seed_demo.py || true

EXPOSE 8000

CMD ["python", "run.py"]
