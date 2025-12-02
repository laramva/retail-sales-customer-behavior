import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
from pathlib import Path

# -----------------------------------
# PATHS – usando a raiz do projeto
# -----------------------------------

# Este arquivo está em: retail-sales-customer-behavior/app.py
PROJECT_ROOT = Path(__file__).resolve().parent

# Pasta data/processed
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"

# Arquivos que o app usa
CLEAN_PATH = DATA_PROCESSED / "retail_clean.csv"
RFM_PATH = DATA_PROCESSED / "customers_rfm.csv"


# -----------------------------------
# LOAD DATA
# -----------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(CLEAN_PATH, parse_dates=["InvoiceDate"])
    rfm = pd.read_csv(RFM_PATH)
    return df, rfm


def prepare_monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Group monthly revenue for line chart."""
    monthly = (
        df.set_index("InvoiceDate")
        .resample("M")["TotalPrice"]
        .sum()
        .reset_index()
    )
    monthly["YearMonth"] = monthly["InvoiceDate"].dt.to_period("M").astype(str)
    return monthly


# -----------------------------------
# MAIN APP
# -----------------------------------
def main():
    st.set_page_config(
        page_title="Retail Sales & Customer Behavior Dashboard",
        layout="wide",
    )

    st.title("🛒 Retail Sales & Customer Behavior Dashboard")

    # Carregar dados
    df, rfm = load_data()

    # ------------------ SIDEBAR FILTERS ------------------
    st.sidebar.header("Filters")

    # Intervalo de datas
    min_date = df["InvoiceDate"].min().date()
    max_date = df["InvoiceDate"].max().date()

    date_range = st.sidebar.date_input(
        "Invoice date range",
        (min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    if isinstance(date_range, tuple):
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

    # Países
    countries = sorted(df["Country"].dropna().unique())
    selected_countries = st.sidebar.multiselect(
        "Countries",
        options=countries,
        default=countries,
    )

    # Segmentos RFM
    segments = sorted(rfm["Segment"].dropna().unique())
    selected_segments = st.sidebar.multiselect(
        "RFM segments",
        options=segments,
        default=segments,
    )

    # ------------------ APPLY FILTERS ------------------
    mask_date = (df["InvoiceDate"].dt.date >= start_date) & (
        df["InvoiceDate"].dt.date <= end_date
    )
    mask_country = df["Country"].isin(selected_countries)

    df_filtered = df[mask_date & mask_country].copy()
    rfm_filtered = rfm[rfm["Segment"].isin(selected_segments)].copy()

    # ------------------ KPIs ------------------
    st.subheader("📌 Key Metrics")

    total_revenue = df_filtered["TotalPrice"].sum()
    total_orders = df_filtered["Invoice"].nunique()
    total_customers = df_filtered["Customer ID"].nunique()
    avg_ticket = total_revenue / total_orders if total_orders > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total revenue", f"${total_revenue:,.0f}")
    col2.metric("Number of orders", f"{total_orders:,}")
    col3.metric("Unique customers", f"{total_customers:,}")
    col4.metric("Average ticket", f"${avg_ticket:,.2f}")

    # ------------------ CHART 1: REVENUE OVER TIME ------------------
    st.subheader("📈 Sales over time")

    if not df_filtered.empty:
        monthly = prepare_monthly_revenue(df_filtered)
        fig_monthly = px.line(
            monthly,
            x="YearMonth",
            y="TotalPrice",
            labels={"YearMonth": "Month", "TotalPrice": "Revenue"},
            title="Monthly revenue",
        )
        fig_monthly.update_traces(mode="lines+markers")
        st.plotly_chart(fig_monthly, use_container_width=True)
    else:
        st.info("No data available for the selected filters.")

    # ------------------ CHART 2: TOP COUNTRIES ------------------
    st.subheader("🌍 Top countries by revenue")

    country_sales = (
        df_filtered.groupby("Country")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    if not country_sales.empty:
        fig_country = px.bar(
            country_sales,
            x="Country",
            y="TotalPrice",
            labels={"TotalPrice": "Revenue"},
            title="Top 10 countries by revenue",
        )
        st.plotly_chart(fig_country, use_container_width=True)
    else:
        st.info("No country data available for the selected filters.")

    # ------------------ CHART 3: RFM SEGMENTS ------------------
    st.subheader("🧩 Customer segments (RFM)")

    seg_counts = (
        rfm_filtered["Segment"]
        .value_counts()
        .rename_axis("Segment")
        .reset_index(name="Customers")
    )

    if not seg_counts.empty:
        fig_seg = px.bar(
            seg_counts,
            x="Segment",
            y="Customers",
            title="Customer count by RFM segment",
        )
        st.plotly_chart(fig_seg, use_container_width=True)
    else:
        st.info("No RFM segment data available for the selected filters.")

    st.markdown("---")
    st.caption(
        "Data source: Online retail transactions • "
        "Project: Retail Sales & Customer Behavior Analysis"
    )


# ⚠️ ESSAS 2 LINHAS SÃO CRUCIAIS
if __name__ == "__main__":
    main()
