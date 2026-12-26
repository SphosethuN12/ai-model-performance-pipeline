import sqlite3
import pandas as pd

DB_PATH = "data/ai_benchmarks.db"
OUTPUT_PATH = "data/processed/monthly_benchmark_summary.csv"


def analyze_monthly_performance():

    print("STARTING MONTHLY PERFORMANCE ANALYSIS")
    print("=" * 60)

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM benchmark_results",
        conn
    )

    conn.close()

    # Convert release dates
    df["release_date"] = pd.to_datetime(
        df["release_date"],
        errors="coerce"
    )

    df = df.dropna(subset=["release_date"])

    # Extract release month
    df["release_month"] = (
        df["release_date"].dt.to_period("M").astype(str)
    )

    # Calculate monthly benchmark averages
    monthly_results = (
        df.groupby(["benchmark", "release_month"])
        .agg(
            average_score=("score", "mean"),
            models_tested=("model_version", "nunique"),
            total_records=("score", "count")
        )
        .reset_index()
        .sort_values(["benchmark", "release_month"])
    )

    print("\nMONTHLY BENCHMARK RESULTS")
    print("-" * 60)

    print(monthly_results.to_string(index=False))

    # Save results
    monthly_results.to_csv(OUTPUT_PATH, index=False)

    print(f"\nResults saved to: {OUTPUT_PATH}")

    print("\nMONTHLY ANALYSIS COMPLETE")


if __name__ == "__main__":
    analyze_monthly_performance()
