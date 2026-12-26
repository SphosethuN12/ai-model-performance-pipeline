# AI Model Performance Pipeline

An end-to-end data engineering project that extracts, cleans, stores, analyses, and visualises AI model benchmark results using Python, SQL, SQLite, and Streamlit.

## Project Overview

The AI industry is evolving rapidly, with new models being released and evaluated across different capabilities.

This project explores AI model performance using benchmark datasets from 2025. It demonstrates how raw benchmark data can be transformed into structured, useful information through a data engineering pipeline.

The project focuses on three benchmarks:

- **GPQA Diamond:** Evaluates advanced scientific reasoning.
- **Math Level 5:** Evaluates advanced mathematical problem-solving.
- **SWE-bench Verified:** Evaluates software engineering capabilities.

## Project Objectives

- Extract benchmark datasets from a source archive.
- Inspect and audit raw datasets.
- Clean and transform benchmark records.
- Store structured data in an SQLite database.
- Analyse model performance across benchmarks.
- Compare results across AI organisations.
- Examine monthly benchmark performance.
- Build an interactive dashboard for exploring results.
- Implement automated data quality tests.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data extraction, transformation and analysis |
| Pandas | Data manipulation and cleaning |
| SQLite | Database storage |
| SQL | Data querying and analysis |
| Matplotlib | Data visualisation |
| Plotly | Interactive dashboard charts |
| Streamlit | Interactive dashboard |
| Pytest | Automated testing |
| Git & GitHub | Version control and project hosting |

## Pipeline Architecture

The project follows an ETL-style workflow:

1. **Extract:** Retrieve benchmark datasets from the source archive.
2. **Inspect:** Examine dataset structure and metadata.
3. **Transform:** Clean and prepare benchmark records.
4. **Load:** Store structured data in SQLite.
5. **Analyse:** Compare model scores, organisations and monthly performance.
6. **Visualise:** Present findings through charts and an interactive dashboard.
7. **Test:** Run automated checks to validate the cleaned dataset.

## Dashboard

The Streamlit dashboard provides:

- Benchmark-specific filtering.
- Organisation performance comparisons.
- Model leaderboards.
- Monthly performance analysis.
- Raw data exploration.
- CSV data downloads.
- Methodology and data limitations.

## Visualisations

The project includes benchmark-specific model comparison charts:

### GPQA Diamond
![GPQA Diamond model comparison](docs/gpqa_diamond_top_models.png)

### Math Level 5
![Math Level 5 model comparison](docs/math_level_5_top_models.png)

### SWE-bench Verified
![SWE-bench Verified model comparison](docs/swe_bench_verified_top_models.png)

## Data Quality and Testing

Automated tests were implemented using Pytest to check:

- Dataset existence.
- Dataset completeness.
- Required columns.
- Valid benchmark scores.
- Duplicate records.

**Latest test results: 5 tests passed.**

Run the tests using:

```bash
pytest -v
```

## Running the Dashboard

Clone the repository:

```bash
git clone https://github.com/SphosethuN12/ai-model-performance-pipeline.git
cd ai-model-performance-pipeline
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

## Project Structure

```text
ai-model-performance-pipeline/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── data_sources.md
│   ├── gpqa_diamond_top_models.png
│   ├── math_level_5_top_models.png
│   └── swe_bench_verified_top_models.png
│
├── sql/
│   └── analysis.sql
│
├── src/
│   ├── extract/
│   ├── transform/
│   ├── load/
│   └── analysis/
│
├── tests/
│   └── test_benchmarks.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Data Limitations

- The dataset covers January to December 2025.
- Different benchmarks evaluate different AI capabilities.
- Monthly averages represent different groups of models, not necessarily improvements in individual models.
- Organisation averages can be influenced by sample sizes and model configurations.
- Results should not be interpreted as a universal ranking of AI model quality.

Refer to [`docs/data_sources.md`](docs/data_sources.md) for dataset source information.

## Skills Demonstrated

- Data engineering and ETL workflows
- Python programming
- Data cleaning and validation
- Relational database management
- SQL analysis
- Exploratory data analysis
- Data visualisation
- Dashboard development
- Automated testing
- Git and GitHub version control

## Author

**Sphosethu Nyanzi**

Aspiring Data and AI Engineer

[GitHub Profile](https://github.com/SphosethuN12)

---

*Built as part of my practical journey into data engineering and AI.*
