import pandas as pd
from openpyxl import load_workbook

file_path = "Customers.xlsx"

# ------------------------------------------------
# 1. Read data (validation only)
# ------------------------------------------------
df = pd.read_excel(file_path)

duplicate_ids = df["customer_id"].duplicated(keep=False)
has_nulls = df.isnull().any(axis=1)

valid_dates = pd.to_datetime(
    df["signup_date"],
    errors="coerce"
).notna()

# ------------------------------------------------
# 2. Calculate status reason
# ------------------------------------------------
status = []

for i in range(len(df)):
    if duplicate_ids[i]:
        status.append("duplicate id")
    elif has_nulls[i]:
        status.append("missing value")
    elif not valid_dates[i]:
        status.append("invalid date")
    else:
        status.append("valid")

# ------------------------------------------------
# 3. Write ONLY new column to SAME Excel
# ------------------------------------------------
wb = load_workbook(file_path)
ws = wb.active

status_col = ws.max_column + 1
ws.cell(row=1, column=status_col).value = "status"

for row_idx, value in enumerate(status, start=2):
    ws.cell(row=row_idx, column=status_col).value = value

# ------------------------------------------------
# 4. Save
# ------------------------------------------------
wb.save(file_path)
