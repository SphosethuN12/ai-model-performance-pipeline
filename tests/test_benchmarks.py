import pandas as pd
from pathlib import Path

DATA_FILE = Path("data/processed/cleaned_benchmarks.csv")


def test_dataset_exists():
    assert DATA_FILE.exists()


def test_dataset_is_not_empty():
    df = pd.read_csv(DATA_FILE)
    assert not df.empty


def test_required_columns_exist():
    df = pd.read_csv(DATA_FILE)

    required_columns = [
        "model_version",
        "score",
        "release_date",
        "organization",
        "country",
        "benchmark"
    ]

    for column in required_columns:
        assert column in df.columns


def test_scores_are_valid():
    df = pd.read_csv(DATA_FILE)

    assert df["score"].notna().all()
    assert df["score"].between(0, 1).all()


def test_no_duplicate_records():
    df = pd.read_csv(DATA_FILE)

    assert not df.duplicated().any()