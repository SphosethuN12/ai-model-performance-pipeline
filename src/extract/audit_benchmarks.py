import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "raw" / "extracted"

files = [
    "gpqa_diamond.csv",
    "math_level_5.csv",
    "swe_bench_verified.csv",
    "mmlu_external.csv"
]

START_DATE = "2025-01-01"
END_DATE = "2025-12-31"

for filename in files:

    df = pd.read_csv(DATA_DIR / filename)

    print("\n" + "=" * 60)
    print(f"DATASET: {filename}")
    print("=" * 60)

    # Identify which date fields are available
    print("\nAvailable date columns:")

    date_columns = [
        column for column in ["Release date", "Started at"]
        if column in df.columns
    ]

    print(date_columns)

    # Examine release dates
    if "Release date" in df.columns:

        release_dates = pd.to_datetime(
            df["Release date"],
            errors="coerce"
        )

        print("\nRelease date range:")
        print("Earliest:", release_dates.min())
        print("Latest:", release_dates.max())

        in_2025 = release_dates.between(
            START_DATE,
            END_DATE
        )

        print("Models released in 2025:", in_2025.sum())

    # Examine evaluation dates, when available
    if "Started at" in df.columns:

        evaluation_dates = pd.to_datetime(
            df["Started at"],
            errors="coerce",
            utc=True
        )

        print("\nEvaluation date range:")
        print("Earliest:", evaluation_dates.min())
        print("Latest:", evaluation_dates.max())

        evaluated_2025 = evaluation_dates.dt.year == 2025

        print("Evaluations conducted in 2025:", evaluated_2025.sum())

    # Examine organizations
    if "Organization" in df.columns:

        print("\nOrganizations represented:")
        print(df["Organization"].value_counts().head(15))