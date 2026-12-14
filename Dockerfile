FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
COPY backend /app/backend
COPY frontend /app/frontend
COPY database /app/database
COPY cloud_start.py /app/cloud_start.py
ENV PYTHONPATH=/app/backend
CMD ["python", "/app/cloud_start.py"]
