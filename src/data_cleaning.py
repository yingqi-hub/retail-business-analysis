"""Reproducible cleaning pipeline for the supplied Superstore CSV."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "sample_superstore.csv"
OUTPUT = ROOT / "data" / "processed" / "retail_orders.csv"
AUDIT = ROOT / "reports" / "cleaning_audit.json"

def snake_case(name: str) -> str:
    return name.strip().lower().replace("-", "_").replace(" ", "_")

def clean_data(source: Path = RAW, output: Path = OUTPUT) -> pd.DataFrame:
    """Validate, standardise, and save line-item data without altering raw input."""
    if not source.exists():
        raise FileNotFoundError(f"Raw data not found: {source}. Place the supplied CSV in data/raw.")
    df = pd.read_csv(source, encoding="cp1252")
    before = df.shape
    df.columns = [snake_case(c) for c in df.columns]
    required = {"row_id","order_id","order_date","ship_date","sales","quantity","discount","profit"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Required columns missing: {sorted(missing)}")
    for col in ("order_date", "ship_date"):
        df[col] = pd.to_datetime(df[col], format="%m/%d/%Y", errors="raise")
    for col in ("sales", "quantity", "discount", "profit"):
        df[col] = pd.to_numeric(df[col], errors="raise")
    exact_duplicates = int(df.duplicated().sum())
    duplicate_row_ids = int(df["row_id"].duplicated().sum())
    invalid = (df["sales"] < 0) | (df["quantity"] <= 0) | ~df["discount"].between(0, 1)
    if invalid.any():
        raise ValueError(f"Found {int(invalid.sum())} invalid rows; review rather than silently deleting them.")
    if duplicate_row_ids:
        raise ValueError(f"row_id is not unique ({duplicate_row_ids} duplicates).")
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        df[col] = df[col].str.strip()
    output.parent.mkdir(parents=True, exist_ok=True)
    export = df.copy()
    export["order_date"] = export["order_date"].dt.strftime("%Y-%m-%d")
    export["ship_date"] = export["ship_date"].dt.strftime("%Y-%m-%d")
    export.to_csv(output, index=False, encoding="utf-8")
    audit = {"source_encoding":"cp1252","rows_before":before[0],"columns_before":before[1],
             "rows_after":len(df),"columns_after":len(df.columns),"exact_duplicates":exact_duplicates,
             "duplicate_row_ids":duplicate_row_ids,"invalid_rows":int(invalid.sum()),
             "missing_values":int(df.isna().sum().sum()),"rows_removed":0}
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    AUDIT.write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print(f"Raw shape: {before}; processed shape: {df.shape}; rows removed: 0")
    return df

if __name__ == "__main__":
    clean_data()
