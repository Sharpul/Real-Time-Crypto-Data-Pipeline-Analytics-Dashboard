import streamlit as st
import psycopg2
import pandas as pd

conn = psycopg2.connect(
    dbname="crypto",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

st.set_page_config(page_title="Crypto Dashboard", layout="wide")

st.title("🚀 Crypto Data Dashboard")

# =========================
# GOLD LAYER (IMPORTANT)
# =========================

query = """
SELECT * FROM daily_price_summary
ORDER BY date DESC;
"""

df = pd.read_sql(query, conn)

if df.empty:
    st.warning("No summary data yet. Run batch job.")
    st.stop()

# Latest metrics
latest = df.iloc[0]

col1, col2 = st.columns(2)

col1.metric("💰 Avg Price (Latest)", f"{latest['avg_price']:.2f}")
col2.metric("📊 Total Trades", f"{latest['trades']:.2f}")

# =========================
# TREND CHART
# =========================

st.subheader("📈 Price Trend")

chart_df = df.sort_values("date")

st.line_chart(chart_df.set_index("date")["avg_price"])

# =========================
# TABLE VIEW
# =========================

st.subheader("📋 Daily Summary")
st.dataframe(df)