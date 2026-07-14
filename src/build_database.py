"""Build the reproducible SQLite analysis database from processed data."""
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "processed" / "retail_orders.csv"
DB = ROOT / "database" / "retail_analysis.db"

def build_database(csv_path: Path = CSV, db_path: Path = DB) -> None:
    """Replace the retail_orders table and add common analytical indexes."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Processed data missing: {csv_path}. Run src/data_cleaning.py first.")
    df = pd.read_csv(csv_path, dtype={"postal_code":"string"})
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as con:
        df.to_sql("retail_orders", con, if_exists="replace", index=False)
        con.executescript("""
        CREATE UNIQUE INDEX idx_retail_row_id ON retail_orders(row_id);
        CREATE INDEX idx_retail_order_id ON retail_orders(order_id);
        CREATE INDEX idx_retail_order_date ON retail_orders(order_date);
        CREATE INDEX idx_retail_customer_id ON retail_orders(customer_id);
        CREATE INDEX idx_retail_product_id ON retail_orders(product_id);
        """)
        count = con.execute("SELECT COUNT(*) FROM retail_orders").fetchone()[0]
    print(f"Built {db_path} with {count:,} rows")

if __name__ == "__main__":
    build_database()
