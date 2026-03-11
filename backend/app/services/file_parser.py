import pandas as pd
from io import BytesIO
from fastapi import UploadFile, HTTPException

ALLOWED_EXTENSIONS = (".csv", ".xlsx")


async def parse_sales_file(file: UploadFile, max_file_size_mb: int = 5) -> str:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is missing.")

    if not file.filename.lower().endswith(ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=400,
            detail="Only .csv and .xlsx files are allowed."
        )

    content = await file.read()

    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    max_bytes = max_file_size_mb * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Max allowed size is {max_file_size_mb} MB."
        )

    try:
        if file.filename.lower().endswith(".csv"):
            df = pd.read_csv(BytesIO(content))
        else:
            df = pd.read_excel(BytesIO(content), engine="openpyxl")
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to parse the file.")

    if df.empty:
        raise HTTPException(status_code=400, detail="The uploaded file has no rows.")

    df.columns = [str(col).strip().lower() for col in df.columns]

    columns = list(df.columns)
    row_count = len(df)
    sample_rows = df.head(8).fillna("").to_dict(orient="records")

    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    numeric_summary = {}
    if numeric_cols:
        stats_df = df[numeric_cols].describe().fillna("")
        numeric_summary = stats_df.to_dict()

    missing_values = df.isnull().sum().to_dict()

    context = f"""
Columns: {columns}
Total rows: {row_count}
Sample rows: {sample_rows}
Numeric summary: {numeric_summary}
Missing values by column: {missing_values}
"""
    return context.strip()