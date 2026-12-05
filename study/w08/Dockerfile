# Build:  docker build -t nw-triage -f study/w08/Dockerfile .
# Run:    docker run -p 8000:8000 --env-file .env nw-triage
# PREDICT FIRST: why copy requirements.txt BEFORE the rest of the code? (Hint: build cache.)
FROM python:3.11-slim
WORKDIR /app
COPY study/w08/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY study/w08/app.py .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
