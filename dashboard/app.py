import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_benchmarks.csv"
)

# Page configuration
st.set_page_config(
    page_title="AI Model Performance Analytics",
    page_icon="🤖",
    layout="wide"
)

# Dashboard heading
st.title("AI Model Performance Analytics")
st.write(
    "Exploring AI model performance across major benchmarks in 2025."
)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

df = load_data()
# Load monthly benchmark summary
MONTHLY_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "monthly_benchmark_summary.csv"
)

@st.cache_data
def load_monthly_data():
    return pd.read_csv(MONTHLY_FILE)

monthly_df = load_monthly_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

organizations = sorted(df["organization"].dropna().unique())

selected_organizations = st.sidebar.multiselect(
    "Select AI Organizations",
    organizations,
    default=organizations
)

benchmarks = sorted(df["benchmark"].dropna().unique())

selected_benchmarks = st.sidebar.multiselect(
    "Select Benchmarks",
    benchmarks,
    default=benchmarks
)

filtered_df = df[
    (df["organization"].isin(selected_organizations)) &
    (df["benchmark"].isin(selected_benchmarks))
]

# KPI metrics
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Results",
    len(filtered_df)
)

col2.metric(
    "AI Organizations",
    filtered_df["organization"].nunique()
)

col3.metric(
    "Benchmarks",
    filtered_df["benchmark"].nunique()
)

st.divider()

# Organisation performance chart
st.subheader("Average Performance by AI Organization")

organization_scores = (
    filtered_df.groupby("organization")["score"]
    .mean()
    .reset_index()
)

organization_scores["score"] *= 100

fig = px.bar(
    organization_scores,
    x="organization",
    y="score",
    labels={
        "organization": "AI Organization",
        "score": "Average Score (%)"
    },
    title="Average Benchmark Scores by Organization"
)

st.plotly_chart(fig, use_container_width='stretch')

# # Benchmark-specific organization comparison
st.subheader("Organization Performance by Benchmark")

if not filtered_df.empty:

    selected_benchmark = st.selectbox(
        "Choose a benchmark",
        sorted(filtered_df["benchmark"].unique())
    )

    benchmark_data = filtered_df[
        filtered_df["benchmark"] == selected_benchmark
    ]

    benchmark_scores = (
        benchmark_data.groupby("organization")["score"]
        .mean()
        .reset_index()
        .sort_values("score", ascending=False)
    )

    benchmark_scores["score"] *= 100

    fig2 = px.bar(
        benchmark_scores,
        x="organization",
        y="score",
        labels={
            "organization": "AI Organization",
            "score": "Average Score (%)"
        },
        title=f"Organization Performance - {selected_benchmark}"
    )

    st.plotly_chart(fig2, width="stretch")

else:
    st.warning("No data available for the selected filters.")

# Monthly Performance Trends
st.divider()
st.subheader("Monthly AI Benchmark Performance")

if not monthly_df.empty:

    selected_trend_benchmark = st.selectbox(
        "Select benchmark for monthly trends",
        sorted(monthly_df["benchmark"].unique()),
        key="trend_benchmark"
    )

    trend_data = monthly_df[
        monthly_df["benchmark"] == selected_trend_benchmark
    ].copy()

    trend_data["average_score"] *= 100

    trend_data = trend_data.sort_values("release_month")

    fig3 = px.line(
        trend_data,
        x="release_month",
        y="average_score",
        markers=True,
        labels={
            "release_month": "Release Month",
            "average_score": "Average Score (%)"
        },
        title=f"Monthly Performance - {selected_trend_benchmark}"
    )

    st.plotly_chart(fig3, width="stretch")

else:
    st.warning("Monthly benchmark data is unavailable.")

# AI Model Leaderboard
st.subheader("AI Model Leaderboard")

if not filtered_df.empty:

    leaderboard_benchmark = st.selectbox(
        "Choose benchmark for leaderboard",
        sorted(filtered_df["benchmark"].unique()),
        key="leaderboard_benchmark"
    )

    leaderboard = filtered_df[
        filtered_df["benchmark"] == leaderboard_benchmark
    ].sort_values(
        "score",
        ascending=False
    )

    leaderboard_display = leaderboard[
        [
            "model_version",
            "organization",
            "score",
            "release_date"
        ]
    ].copy()

    leaderboard_display["score"] = (
        leaderboard_display["score"] * 100
    ).round(2)

    leaderboard_display = leaderboard_display.rename(
        columns={"score": "Score (%)"}
    )

    st.dataframe(
        leaderboard_display,
        width="stretch",
        hide_index=True
    )

else:
    st.warning("No models available for the selected filters.")

 # Raw Benchmark Data Explorer
st.divider()

st.subheader("Explore Benchmark Dataset")

st.write(
    "Explore the underlying AI model benchmark records."
)
st.markdown("""
### Project Overview

This dashboard analyses AI model performance across three
major benchmarks:

- **GPQA Diamond:** Graduate-level scientific reasoning.
- **Math Level 5:** Advanced mathematical problem-solving.
- **SWE-bench Verified:** Software engineering problem-solving.

Use the filters to explore organizations, compare benchmark
results, and investigate individual model performance.
""")

st.divider()

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

st.caption(
    f"Displaying {len(filtered_df)} benchmark records."
)

# Download filtered benchmark data
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Benchmark Data (CSV)",
    data=csv_data,
    file_name="filtered_ai_benchmarks.csv",
    mime="text/csv"
)
# Methodology and Limitations
st.divider()

with st.expander("Methodology and Data Limitations"):

    st.markdown("""
    ### Methodology

    - Benchmark results were extracted from the source dataset.
    - Data was cleaned and stored for analysis.
    - Scores were grouped by benchmark and organization.
    - Monthly averages were calculated using model release dates.
    - Interactive charts were created using Plotly.

    ### Data Limitations

    - The dataset covers January to December 2025.
    - Different benchmarks measure different AI capabilities.
    - Monthly averages represent different groups of models.
    - Organization averages may be affected by sample sizes.
    - Results should not be interpreted as a universal ranking
      of AI model quality.
    """)
