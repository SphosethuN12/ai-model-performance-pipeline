import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw" / "extracted"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

FILES = {
    "gpqa_diamond.csv": "mean_score",
    "math_level_5.csv": "mean_score",
    "swe_bench_verified.csv": "mean_score",
    "mmlu_external.csv": "EM"
}


def clean_benchmarks():

    print("STARTING DATA TRANSFORMATION")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    cleaned_datasets = []

    for filename, score_column in FILES.items():

        print(f"\nProcessing: {filename}")

        df = pd.read_csv(RAW_DIR / filename)

        # Standardise the benchmark score column
        df = df.rename(columns={
            score_column: "score",
            "Model version": "model_version",
            "Release date": "release_date",
            "Organization": "organization",
            "Country": "country"
        })

        # Add benchmark name
        df["benchmark"] = filename.replace(".csv", "")

        # Select consistent columns
        required_columns = [
            "model_version",
            "score",
            "release_date",
            "organization",
            "country",
            "benchmark"
        ]

        df = df[required_columns]

        # Convert dates and scores
        df["release_date"] = pd.to_datetime(
            df["release_date"],
            errors="coerce"
        )

        df["score"] = pd.to_numeric(
            df["score"],
            errors="coerce"
        )

        # Remove records without essential information
        df = df.dropna(
            subset=[
                "model_version",
                "score",
                "release_date",
                "organization"
            ]
        )

        # Keep only models released during 2025
        df = df[
            (df["release_date"] >= "2025-01-01") &
            (df["release_date"] < "2026-01-01")
        ]

        cleaned_datasets.append(df)

        print(f"Records retained: {len(df)}")

    # Combine all benchmark datasets
    combined = pd.concat(
        cleaned_datasets,
        ignore_index=True
    )

    # Save transformed data
    output_file = PROCESSED_DIR / "cleaned_benchmarks.csv"

    combined.to_csv(output_file, index=False)

    print("\nTRANSFORMATION COMPLETED")
    print(f"Total records: {len(combined)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    clean_benchmarks()