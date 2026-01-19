from fastapi import APIRouter
from sqlalchemy import create_engine, text
from typing import Optional
from datetime import date
import os

router = APIRouter()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set")

engine = create_engine(DATABASE_URL)


@router.get("/customers")
def get_customers(
    limit: Optional[int] = None,
    signup_after: Optional[date] = None
):
    query = "SELECT * FROM public.customers"
    params = {}
    conditions = []

    if signup_after:
        conditions.append("signup_date >= :signup_after")
        params["signup_after"] = signup_after

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY signup_date DESC"

    if limit:
        query += " LIMIT :limit"
        params["limit"] = limit

    with engine.connect() as conn:
        result = conn.execute(text(query), params)
        return result.mappings().all()


@router.get("/customers/{customer_id}")
def get_customer(customer_id: str):
    with engine.connect() as conn:
        result = conn.execute(
            text(
                "SELECT * FROM public.customers WHERE customer_id = :cid"
            ),
            {"cid": customer_id}
        ).mappings().first()

        if not result:
            return {"error": "Customer not found"}

        return result


@router.get("/customers/count")
def count_customers():
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT COUNT(*) FROM public.customers")
        ).scalar()
        return {"total_customers": result}
