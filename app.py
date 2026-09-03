import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="COVID-19 Data Warehouse Dashboard",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS - PROFESSIONAL UI
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

/* Main Title */
h1 {
    color: #0f172a !important;
    font-size: 42px !important;
    font-weight: 800 !important;
}

/* Section Headings */
h2, h3 {
    color: #1e293b !important;
    font-weight: 700 !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #ffffff !important;
    border: 1px solid #dbe3ef !important;
    border-radius: 16px !important;
    padding: 22px 20px !important;
    box-shadow: 0px 4px 12px rgba(15, 23, 42, 0.08) !important;
    min-height: 150px !important;
}

/* Metric Label */
div[data-testid="stMetricLabel"] p {
    font-size: 18px !important;
    font-weight: 700 !important;
    color: #334155 !important;
}

/* Metric Value */
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] > div {
    font-size: 36px !important;
    font-weight: 900 !important;
    color: #111827 !important;
}

/* ============================================================
   SIDEBAR
   ============================================================ */

section[data-testid="stSidebar"] {
    background-color: #1f4e79 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
    font-weight: 800 !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] hr {
    border-color: rgba(255, 255, 255, 0.3) !important;
}

/* ============================================================
   CHARTS
   ============================================================ */

div[data-testid="stPlotlyChart"] {
    background-color: white;
    border-radius: 12px;
}

/* ============================================================
   DATAFRAME
   ============================================================ */

div[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #dbe3ef !important;
}

/* ============================================================
   RESPONSIVE DESIGN
   ============================================================ */

@media (max-width: 768px) {

    h1 {
        font-size: 30px !important;
    }

    div[data-testid="stMetric"] {
        min-height: 120px !important;
        padding: 15px !important;
    }

    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] > div {
        font-size: 26px !important;
    }

    div[data-testid="stMetricLabel"] p {
        font-size: 14px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# FIND CSV FILE
# ============================================================

def find_csv_file():

    possible_paths = [
        Path("WHO-COVID-19-global-daily-data.csv"),
        Path("data/WHO-COVID-19-global-daily-data.csv"),
        Path("./WHO-COVID-19-global-daily-data.csv"),
    ]

    for path in possible_paths:
        if path.exists():
            return path

    return None


# ============================================================
# LOAD WHO COVID DATA
# ============================================================

@st.cache_data
def load_data():

    csv_path = find_csv_file()

    if csv_path is None:
        raise FileNotFoundError(
            "WHO-COVID-19-global-daily-data.csv was not found."
        )

    df = pd.read_csv(csv_path)

    # --------------------------------------------------------
    # Clean column names
    # --------------------------------------------------------

    df.columns = df.columns.str.strip()

    # --------------------------------------------------------
    # Required columns
    # --------------------------------------------------------

    required_columns = [
        "Date_reported",
        "Country_code",
        "Country",
        "WHO_region",
        "New_cases",
        "Cumulative_cases",
        "New_deaths",
        "Cumulative_deaths"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns in CSV: {missing_columns}"
        )

    # --------------------------------------------------------
    # Date conversion
    # --------------------------------------------------------

    df["Date_reported"] = pd.to_datetime(
        df["Date_reported"],
        errors="coerce"
    )

    # Remove invalid dates
    df = df.dropna(subset=["Date_reported"])

    # --------------------------------------------------------
    # Numeric conversion
    # --------------------------------------------------------

    numeric_columns = [
        "New_cases",
        "Cumulative_cases",
        "New_deaths",
        "Cumulative_deaths"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        ).fillna(0)

    # --------------------------------------------------------
    # Text cleanup
    # --------------------------------------------------------

    df["Country"] = (
        df["Country"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    df["Country_code"] = (
        df["Country_code"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    df["WHO_region"] = (
        df["WHO_region"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    # --------------------------------------------------------
    # Create date attributes
    # --------------------------------------------------------

    df["year"] = df["Date_reported"].dt.year

    df["month"] = df["Date_reported"].dt.month

    df["month_name"] = (
        df["Date_reported"]
        .dt.month_name()
    )

    df["quarter"] = (
        "Q"
        + df["Date_reported"]
        .dt.quarter
        .astype(str)
    )

    # --------------------------------------------------------
    # Rename columns for dashboard
    # --------------------------------------------------------

    df = df.rename(
        columns={
            "Date_reported": "full_date",
            "Country": "country_name",
            "Country_code": "country_code",
            "WHO_region": "who_region",
            "New_cases": "new_cases",
            "Cumulative_cases": "cumulative_cases",
            "New_deaths": "new_deaths",
            "Cumulative_deaths": "cumulative_deaths"
        }
    )

    # --------------------------------------------------------
    # Sort data
    # --------------------------------------------------------

    df = df.sort_values(
        ["full_date", "country_name"]
    ).reset_index(drop=True)

    return df


# ============================================================
# LOAD DATA
# ============================================================

try:

    df = load_data()

except FileNotFoundError as e:

    st.error("❌ COVID-19 CSV file not found.")

    st.info(
        "Please upload WHO-COVID-19-global-daily-data.csv "
        "to the same GitHub repository as app.py."
    )

    st.code(str(e))

    st.stop()

except Exception as e:

    st.error("❌ Error while loading COVID-19 data.")

    st.code(str(e))

    st.stop()


# ============================================================
# HEADER
# ============================================================

st.title("🦠 COVID-19 Data Warehouse Dashboard")

st.markdown(
    """
    <p style="
        font-size:20px;
        color:#475569;
        margin-top:-15px;
    ">
        Interactive Analytics Dashboard | WHO Global COVID-19 Data
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.title("🔍 Dashboard Filters")

st.sidebar.markdown(
    "Use the filters below to explore COVID-19 data."
)


# ============================================================
# YEAR FILTER
# ============================================================

years = sorted(
    df["year"]
    .dropna()
    .unique()
    .tolist()
)

selected_years = st.sidebar.multiselect(
    "📅 Select Year",
    options=years,
    default=years
)


# ============================================================
# WHO REGION FILTER
# ============================================================

regions = sorted(
    df["who_region"]
    .fillna("Unknown")
    .unique()
    .tolist()
)

selected_regions = st.sidebar.multiselect(
    "🌍 Select WHO Region",
    options=regions,
    default=regions
)


# ============================================================
# COUNTRY FILTER
# ============================================================

countries = sorted(
    df["country_name"]
    .dropna()
    .unique()
    .tolist()
)

selected_countries = st.sidebar.multiselect(
    "🏳️ Select Country",
    options=countries,
    default=countries
)


# ============================================================
# SIDEBAR DATA INFORMATION
# ============================================================

st.sidebar.divider()

st.sidebar.markdown(
    "### 📊 Data Information"
)

st.sidebar.write(
    f"Total Records: {len(df):,}"
)

st.sidebar.write(
    f"Countries: {df['country_name'].nunique():,}"
)

st.sidebar.write(
    f"Start Date: {df['full_date'].min().date()}"
)

st.sidebar.write(
    f"End Date: {df['full_date'].max().date()}"
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df[
    (df["year"].isin(selected_years))
    &
    (df["who_region"].isin(selected_regions))
    &
    (df["country_name"].isin(selected_countries))
].copy()


# ============================================================
# EMPTY DATA CHECK
# ============================================================

if filtered_df.empty:

    st.warning(
        "⚠️ No data available for selected filters."
    )

    st.stop()


# ============================================================
# LATEST RECORD OF EACH COUNTRY
# ============================================================

latest_country_data = (
    filtered_df
    .sort_values("full_date")
    .groupby("country_name", as_index=False)
    .tail(1)
    .copy()
)


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_cases = int(
    latest_country_data["cumulative_cases"].sum()
)

total_deaths = int(
    latest_country_data["cumulative_deaths"].sum()
)

total_countries = int(
    latest_country_data["country_name"].nunique()
)

total_new_cases = int(
    filtered_df["new_cases"].sum()
)


# ============================================================
# GLOBAL COVID-19 OVERVIEW
# ============================================================

st.markdown(
    """
    <h2 style="
        font-size:28px;
        margin-bottom:20px;
    ">
        📊 Global COVID-19 Overview
    </h2>
    """,
    unsafe_allow_html=True
)


metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)


with metric_col1:

    st.metric(
        label="Total Confirmed Cases",
        value=f"{total_cases:,.0f}"
    )


with metric_col2:

    st.metric(
        label="Total Deaths",
        value=f"{total_deaths:,.0f}"
    )


with metric_col3:

    st.metric(
        label="Countries Covered",
        value=f"{total_countries:,}"
    )


with metric_col4:

    st.metric(
        label="Total New Cases",
        value=f"{total_new_cases:,.0f}"
    )


st.divider()


# ============================================================
# DAILY COVID TREND
# ============================================================

st.subheader("📈 COVID-19 Daily Cases Trend")


daily_trend = (
    filtered_df
    .groupby("full_date", as_index=False)
    .agg(
        new_cases=("new_cases", "sum"),
        new_deaths=("new_deaths", "sum")
    )
)


fig_trend = px.line(
    daily_trend,
    x="full_date",
    y="new_cases",
    title="Global Daily New COVID-19 Cases",
    markers=False
)


fig_trend.update_layout(
    xaxis_title="Date",
    yaxis_title="New Cases",
    height=450,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    ),
    hovermode="x unified"
)


st.plotly_chart(
    fig_trend,
    use_container_width=True
)


# ============================================================
# DAILY DEATH TREND
# ============================================================

st.subheader("☠️ Daily COVID-19 Death Trend")


fig_death_trend = px.line(
    daily_trend,
    x="full_date",
    y="new_deaths",
    title="Global Daily New COVID-19 Deaths"
)


fig_death_trend.update_layout(
    xaxis_title="Date",
    yaxis_title="New Deaths",
    height=400,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    ),
    hovermode="x unified"
)


st.plotly_chart(
    fig_death_trend,
    use_container_width=True
)


# ============================================================
# MONTHLY ANALYSIS
# ============================================================

st.subheader("📅 Monthly COVID-19 Analysis")


monthly_data = (
    filtered_df
    .groupby(
        ["year", "month", "month_name"],
        as_index=False
    )
    .agg(
        new_cases=("new_cases", "sum"),
        new_deaths=("new_deaths", "sum")
    )
)


monthly_data = monthly_data.sort_values(
    ["year", "month"]
)


monthly_data["period"] = (
    monthly_data["month_name"]
    + " "
    + monthly_data["year"].astype(str)
)


fig_monthly = px.bar(
    monthly_data,
    x="period",
    y=["new_cases", "new_deaths"],
    barmode="group",
    title="Monthly New Cases and Deaths"
)


fig_monthly.update_layout(
    xaxis_title="Month",
    yaxis_title="Count",
    height=500,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=100
    ),
    xaxis_tickangle=-45
)


st.plotly_chart(
    fig_monthly,
    use_container_width=True
)


# ============================================================
# TOP 10 COUNTRIES
# ============================================================

chart_col1, chart_col2 = st.columns(2)


# ============================================================
# TOP 10 BY CASES
# ============================================================

with chart_col1:

    st.subheader("🏆 Top 10 Countries by Cases")

    top_cases = (
        latest_country_data
        .sort_values(
            "cumulative_cases",
            ascending=False
        )
        .head(10)
    )

    fig_cases = px.bar(
        top_cases,
        x="cumulative_cases",
        y="country_name",
        orientation="h",
        title="Countries with Highest COVID-19 Cases",
        text="cumulative_cases"
    )

    fig_cases.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        },
        xaxis_title="Cumulative Cases",
        yaxis_title="Country",
        height=500
    )

    fig_cases.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(
        fig_cases,
        use_container_width=True
    )


# ============================================================
# TOP 10 BY DEATHS
# ============================================================

with chart_col2:

    st.subheader("☠️ Top 10 Countries by Deaths")

    top_deaths = (
        latest_country_data
        .sort_values(
            "cumulative_deaths",
            ascending=False
        )
        .head(10)
    )

    fig_deaths = px.bar(
        top_deaths,
        x="cumulative_deaths",
        y="country_name",
        orientation="h",
        title="Countries with Highest COVID-19 Deaths",
        text="cumulative_deaths"
    )

    fig_deaths.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        },
        xaxis_title="Cumulative Deaths",
        yaxis_title="Country",
        height=500
    )

    fig_deaths.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(
        fig_deaths,
        use_container_width=True
    )


# ============================================================
# WHO REGION ANALYSIS
# ============================================================

st.divider()

st.subheader("🌍 WHO Region Analysis")


region_data = (
    latest_country_data
    .groupby(
        "who_region",
        as_index=False
    )
    .agg(
        total_cases=("cumulative_cases", "sum"),
        total_deaths=("cumulative_deaths", "sum")
    )
)


region_col1, region_col2 = st.columns(2)


# ============================================================
# REGION CASE DISTRIBUTION
# ============================================================

with region_col1:

    fig_region_cases = px.pie(
        region_data,
        names="who_region",
        values="total_cases",
        title="COVID-19 Cases Distribution by WHO Region",
        hole=0.35
    )

    fig_region_cases.update_layout(
        height=500
    )

    st.plotly_chart(
        fig_region_cases,
        use_container_width=True
    )


# ============================================================
# REGION DEATHS
# ============================================================

with region_col2:

    fig_region_deaths = px.bar(
        region_data,
        x="who_region",
        y="total_deaths",
        title="COVID-19 Deaths by WHO Region",
        text="total_deaths"
    )

    fig_region_deaths.update_layout(
        xaxis_title="WHO Region",
        yaxis_title="Total Deaths",
        height=500
    )

    fig_region_deaths.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(
        fig_region_deaths,
        use_container_width=True
    )


# ============================================================
# WHO REGION SUMMARY TABLE
# ============================================================

st.subheader("📋 WHO Region Summary")


region_summary = region_data.copy()

region_summary["total_cases"] = (
    region_summary["total_cases"]
    .astype(int)
)

region_summary["total_deaths"] = (
    region_summary["total_deaths"]
    .astype(int)
)

region_summary = region_summary.rename(
    columns={
        "who_region": "WHO Region",
        "total_cases": "Total Cases",
        "total_deaths": "Total Deaths"
    }
)

st.dataframe(
    region_summary,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# DATA EXPLORER
# ============================================================

st.divider()

st.subheader("🔎 COVID-19 Data Explorer")


st.info(
    f"Showing {len(filtered_df):,} COVID-19 records"
)


display_columns = [
    "full_date",
    "country_name",
    "country_code",
    "who_region",
    "new_cases",
    "cumulative_cases",
    "new_deaths",
    "cumulative_deaths"
]


display_df = (
    filtered_df[display_columns]
    .sort_values(
        "full_date",
        ascending=False
    )
    .copy()
)


# Rename columns for display

display_df = display_df.rename(
    columns={
        "full_date": "Date",
        "country_name": "Country",
        "country_code": "Country Code",
        "who_region": "WHO Region",
        "new_cases": "New Cases",
        "cumulative_cases": "Cumulative Cases",
        "new_deaths": "New Deaths",
        "cumulative_deaths": "Cumulative Deaths"
    }
)


st.dataframe(
    display_df,
    use_container_width=True,
    height=450,
    hide_index=True
)


# ============================================================
# DOWNLOAD FILTERED DATA
# ============================================================

st.subheader("⬇️ Download Data")


csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label="⬇️ Download Filtered COVID-19 Data",
    data=csv_data,
    file_name="covid_dashboard_filtered_data.csv",
    mime="text/csv"
)


# ============================================================
# DATASET INFORMATION
# ============================================================

st.divider()

st.subheader("ℹ️ Dataset Information")


info_col1, info_col2, info_col3, info_col4 = st.columns(4)


with info_col1:

    st.metric(
        "Dataset Records",
        f"{len(df):,}"
    )


with info_col2:

    st.metric(
        "Dataset Columns",
        f"{8}"
    )


with info_col3:

    st.metric(
        "Countries",
        f"{df['country_name'].nunique():,}"
    )


with info_col4:

    st.metric(
        "WHO Regions",
        f"{df['who_region'].nunique():,}"
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748b;
        padding:20px;
        font-size:14px;
    ">
        🦠 COVID-19 Data Warehouse Dashboard <br>
        Built using Python • Streamlit • Pandas • Plotly <br>
        Data Source: WHO Global COVID-19 Dataset
    </div>
    """,
    unsafe_allow_html=True
)