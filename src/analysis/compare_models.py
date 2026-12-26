import sqlite3
import pandas as pd

DB_PATH = "data/ai_benchmarks.db"


def compare_models():

    print("STARTING AI MODEL COMPARISON")
    print("=" * 60)

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM benchmark_results",
        conn
    )

    conn.close()

    # Group results by benchmark
    benchmarks = df["benchmark"].unique()

    for benchmark in benchmarks:

        print(f"\nBENCHMARK: {benchmark}")
        print("-" * 60)

        benchmark_data = df[
            df["benchmark"] == benchmark
        ]

        comparison = benchmark_data.sort_values(
            by="score",
            ascending=False
        )

        print(
            comparison[
                ["model_version", "organization", "score"]
            ].head(10).to_string(index=False)
        )

    print("\nMODEL COMPARISON COMPLETE")


if __name__ == "__main__":
    compare_models()
