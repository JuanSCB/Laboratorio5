# Minimal Dockerfile for Flask + Gunicorn
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
ENV FLASK_APP=run.py
ENV PYTHONUNBUFFERED=1
CMD ["gunicorn", "run:app", "-b", "0.0.0.0:8000", "-w", "4"]
