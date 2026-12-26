import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "data/ai_benchmarks.db"

def visualize_benchmarks():

    print("CREATING BENCHMARK VISUALIZATIONS")

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM benchmark_results",
        conn
    )

    conn.close()

    for benchmark in df["benchmark"].unique():

        benchmark_data = df[df["benchmark"] == benchmark]

        top_models = benchmark_data.sort_values(
            by="score",
            ascending=False
        ).head(10)

        plt.figure(figsize=(12, 6))

        plt.barh(
            top_models["model_version"],
            top_models["score"]
        )

        plt.xlabel("Benchmark Score")
        plt.ylabel("AI Model")
        plt.title(f"Top 10 AI Models - {benchmark}")

        plt.gca().invert_yaxis()

        plt.tight_layout()

        plt.savefig(
            f"docs/{benchmark}_top_models.png"
        )

        plt.close()

        print(f"Chart created for {benchmark}")

    print("VISUALIZATION COMPLETE")


if __name__ == "__main__":
    visualize_benchmarks()