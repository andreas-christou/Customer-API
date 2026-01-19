# 1️⃣ Base image
FROM python:3.11-slim

# 2️⃣ Folder Path inside container
WORKDIR /app

# 3️⃣ Copy requirements & install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4️⃣ Copy project
COPY . .

# 5️⃣ Port 8000 (FastAPI)
EXPOSE 8000

# 6️⃣ Starts FastAPI
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
