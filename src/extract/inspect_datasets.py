import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "raw" / "extracted"

# Important datasets to inspect
files = [
    "gpqa_diamond.csv",
    "math_level_5.csv",
    "swe_bench_verified.csv",
    "mmlu_external.csv",
    "model_metadata.csv",
    "benchmark_metadata.csv"
]

for filename in files:

    file_path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print(f"DATASET: {filename}")
    print("=" * 60)

    df = pd.read_csv(file_path)

    print(f"\nNumber of rows: {df.shape[0]}")
    print(f"Number of columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 3 records:")
    print(df.head(3).to_string())