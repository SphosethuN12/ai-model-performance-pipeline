import zipfile
from pathlib import Path

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Define file locations
ZIP_FILE = BASE_DIR / "data" / "raw" / "benchmark_data.zip"
OUTPUT_DIR = BASE_DIR / "data" / "raw" / "extracted"

def extract_benchmarks():

    print("STARTING DATA EXTRACTION")

    # Check whether the ZIP file exists
    if not ZIP_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {ZIP_FILE}")

    # Create extraction directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Open and inspect the ZIP archive
    with zipfile.ZipFile(ZIP_FILE, "r") as archive:

        files = archive.namelist()

        print(f"\nFiles found in ZIP: {len(files)}")

        for filename in files:
            print(filename)

        # Extract archive contents
        archive.extractall(OUTPUT_DIR)

    print("\nExtraction completed successfully!")
    print(f"Files extracted to: {OUTPUT_DIR}")


if __name__ == "__main__":
    extract_benchmarks()
