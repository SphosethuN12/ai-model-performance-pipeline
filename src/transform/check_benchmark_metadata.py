import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

METADATA_FILE = (
    BASE_DIR
    / "data"
    / "raw"
    / "extracted"
    / "benchmark_metadata.csv"
)

df = pd.read_csv(METADATA_FILE)

benchmarks = [
    "gpqa_diamond",
    "math_level_5",
    "swe_bench_verified",
    "mmlu_external"
]

selected = df[df["source_file"].isin(benchmarks)]

columns = [
    "benchmark",
    "source_file",
    "score_column",
    "scale",
    "random_baseline",
    "score_ceiling"
]

print("\nOFFICIAL BENCHMARK SCORING DEFINITIONS")
print("=" * 60)

print(selected[columns].to_string(index=False))