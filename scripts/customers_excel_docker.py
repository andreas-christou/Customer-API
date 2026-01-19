import pandas as pd
from sqlalchemy import create_engine
import os

# ------------------------------------------------
# 0. DB CONNECTION
# ------------------------------------------------


DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set")

engine = create_engine(DATABASE_URL)

# ------------------------------------------------
# 1. Read Excel
# ------------------------------------------------
file_path = "Customers.xlsx"
df = pd.read_excel(file_path)

# ------------------------------------------------
# 2. Validations
# ------------------------------------------------
duplicate_ids = df["customer_id"].duplicated(keep=False)
has_nulls = df.isnull().any(axis=1)

valid_dates = pd.to_datetime(
    df["signup_date"],
    errors="coerce"
).notna()

# ------------------------------------------------
# 3. Status column
# ------------------------------------------------
def get_status(i):
    if duplicate_ids[i]:
        return "duplicate id"
    elif has_nulls[i]:
        return "missing value"
    elif not valid_dates[i]:
        return "invalid date"
    else:
        return "valid"

df["status"] = [get_status(i) for i in range(len(df))]

# ------------------------------------------------
# 4. Split DataFrames
# ------------------------------------------------
customers_df = df[df["status"] == "valid"].drop(columns=["status"])
rejected_df = df[df["status"] != "valid"]

# ------------------------------------------------
# 5. Write to PostgreSQL (public schema)
# ------------------------------------------------
from sqlalchemy.types import VARCHAR

customers_df.to_sql(
    "customers",
    engine,
    schema="public",
    if_exists="replace",
    index=False,
    dtype={"customer_id": VARCHAR(50)}  # varchar(50)
)

rejected_df.to_sql(
    "rejected_customers",
    engine,
    schema="public",
    if_exists="replace",
    index=False,
    dtype={"customer_id": VARCHAR(50)}
)

print("Data loaded successfully in public schema!")
