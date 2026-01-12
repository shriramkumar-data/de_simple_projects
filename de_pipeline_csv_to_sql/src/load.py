import pandas as pd
from pathlib import Path
import sqlite3


def save_parquet(df, file_name='clean_data.parquet'):
    file_path = Path(__file__).resolve().parents[1]
    output_path = file_path / "data" / "processed" / file_name
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"The file is saved to {output_path}")


def save_to_db(df, db_name="orders.db", table_name="orders"):
    file_path = Path(__file__).resolve().parents[1]
    output_path = file_path / "data" / "processed" / db_name
    output_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(output_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()
    