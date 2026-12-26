import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = BASE_DIR / "data" / "processed" / "cleaned_benchmarks.csv"
DATABASE_FILE = BASE_DIR / "data" / "ai_benchmarks.db"


def load_benchmarks():

    print("STARTING DATABASE LOADING")

    # Check whether cleaned data exists
    if not DATA_FILE.exists():
        raise FileNotFoundError("Cleaned benchmark data not found!")

    # Read cleaned data
    df = pd.read_csv(DATA_FILE)

    # Connect to SQLite database
    connection = sqlite3.connect(DATABASE_FILE)

    # Load data into a database table
    df.to_sql(
        "benchmark_results",
        connection,
        if_exists="replace",
        index=False
    )

    # Verify records loaded
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM benchmark_results")

    total_records = cursor.fetchone()[0]

    connection.close()

    print("\nDATABASE LOADING COMPLETED")
    print(f"Records loaded: {total_records}")
    print(f"Database location: {DATABASE_FILE}")


if __name__ == "__main__":
    load_benchmarks()