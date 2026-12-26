import sqlite3
import pandas as pd

DB_PATH = "data/ai_benchmarks.db"


def analyze_organizations():

    print("STARTING ORGANIZATION ANALYSIS")
    print("=" * 60)

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM benchmark_results",
        conn
    )

    conn.close()

    # Calculate average scores by organization
    results = (
        df.groupby(["benchmark", "organization"])
        .agg(
            average_score=("score", "mean"),
            highest_score=("score", "max"),
            models_tested=("model_version", "nunique"),
            total_records=("score", "count")
        )
        .reset_index()
        .sort_values(
            ["benchmark", "average_score"],
            ascending=[True, False]
        )
    )

    for benchmark in results["benchmark"].unique():

        print(f"\nBENCHMARK: {benchmark}")
        print("-" * 60)

        benchmark_results = results[
            results["benchmark"] == benchmark
        ]

        print(
            benchmark_results.to_string(index=False)
        )

    print("\nORGANIZATION ANALYSIS COMPLETE")


if __name__ == "__main__":
    analyze_organizations()
