import sqlite3
import pandas as pd

DB_PATH = "data/ai_benchmarks.db"

def analyze_benchmarks():

    print("STARTING BENCHMARK ANALYSIS")
    print("=" * 50)

    conn = sqlite3.connect(DB_PATH)

    query = "SELECT * FROM benchmark_results"

    df = pd.read_sql_query(query, conn)

    conn.close()

    print("\nDATASET OVERVIEW")
    print(df.head())

    print("\nDATASET INFORMATION")
    print(df.info())

    print("\nTOTAL RECORDS")
    print(len(df))

    print("\nMISSING VALUES")
    print(df.isnull().sum())

    print("\nUNIQUE AI MODELS")
    print(df["model_version"].nunique())

    print("\nUNIQUE BENCHMARKS")
    print(df["benchmark"].nunique())

    print("\nBENCHMARK ANALYSIS COMPLETE")


if __name__ == "__main__":
    analyze_benchmarks()

