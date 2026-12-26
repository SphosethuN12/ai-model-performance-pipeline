import sqlite3
import pandas as pd

DB_PATH = "data/ai_benchmarks.db"


def analyze_performance_trends():

    print("STARTING PERFORMANCE TREND ANALYSIS")
    print("=" * 60)

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM benchmark_results",
        conn
    )

    conn.close()

    # Convert release dates into datetime format
    df["release_date"] = pd.to_datetime(
        df["release_date"],
        errors="coerce"
    )

    # Remove records with invalid dates
    df = df.dropna(subset=["release_date"])

    # Extract release year
    df["release_year"] = df["release_date"].dt.year

    print("\nRELEASE DATE OVERVIEW")
    print("Earliest release:", df["release_date"].min())
    print("Latest release:", df["release_date"].max())

    print("\nAVERAGE PERFORMANCE BY RELEASE YEAR")
    print("-" * 60)

    yearly_results = (
        df.groupby(["benchmark", "release_year"])
        .agg(
            average_score=("score", "mean"),
            models_tested=("model_version", "nunique"),
            total_records=("score", "count")
        )
        .reset_index()
        .sort_values(["benchmark", "release_year"])
    )

    print(yearly_results.to_string(index=False))

    print("\nPERFORMANCE TREND ANALYSIS COMPLETE")


if __name__ == "__main__":
    analyze_performance_trends()
