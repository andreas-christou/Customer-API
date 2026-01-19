# Customer Data API

Backend API for loading, validating and serving customer data.

## Tech Stack
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy (Core)
- Docker & Docker Compose

## Features
- Load customer data from Excel
- Data validation & rejection handling
- REST API endpoints
- Dockerized environment

## API Endpoints
- `GET /customers`
- `GET /customers/{customer_id}`
- `GET /customers/count`

## Run locally
```bash
uvicorn main:app --reload
```

## Run with Docker
docker compose up --build

## Folders
python-customer-api/
│
├── app/
│ ├── main.py
│ ├── routes/
│ │ └── customers.py
├── scripts/
│   ├── customers_excel.py
│   └── customers_postgresql.py
│   └── customers_excel_docker.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── README.md
├── .gitignore

## Notes
This project demonstrates a complete data pipeline:
Excel → Validation → PostgreSQL → REST API.