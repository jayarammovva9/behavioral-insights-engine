import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

st.set_page_config(page_title="Behavioral Insights Engine", layout="wide")

engine = create_engine(
    "postgresql+psycopg2://postgres:240504@localhost:5432/behavioral_insights"
)

@st.cache_data
def load_data():
    query = """
    SELECT
        c.id,
        c.overall_rating,
        s.customer_segment,
        b.consumer_frustration_index,
        b.improvement_priority_score,
        b.brand_risk_indicator,
        r.recommended_action
    FROM customer_clean c
    JOIN customer_segments s ON c.id = s.id
    JOIN customer_behavior_metrics b ON c.id = b.id
    JOIN customer_recommendations r ON c.id = r.id
    """
    return pd.read_sql(query, engine)

df = load_data()

st.title("Behavioral Insights Engine Dashboard")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Customers", len(df))
k2.metric("Average Frustration", round(df["consumer_frustration_index"].mean(), 2))
k3.metric("Average Priority", round(df["improvement_priority_score"].mean(), 2))
k4.metric("High Risk Customers", int(df["brand_risk_indicator"].sum()))

segment_count_df = (
    df.groupby("customer_segment")
      .size()
      .reset_index(name="count")
)

st.subheader("Customer Segment Distribution")

fig_seg = px.bar(
    segment_count_df,
    x="customer_segment",
    y="count",
    labels={
        "customer_segment": "Customer Segment",
        "count": "Number of Customers"
    },
    title="Customer Segment Distribution"
)

st.plotly_chart(fig_seg, use_container_width=True)

st.subheader("Behavioral Metrics Overview")

fig_scatter = px.scatter(
    df,
    x="consumer_frustration_index",
    y="improvement_priority_score",
    color="customer_segment",
    title="Frustration vs Improvement Priority"
)

st.plotly_chart(fig_scatter, use_container_width=True)

st.subheader("Recommended Actions")

st.dataframe(
    df[
        [
            "customer_segment",
            "overall_rating",
            "consumer_frustration_index",
            "improvement_priority_score",
            "recommended_action"
        ]
    ].sort_values("improvement_priority_score", ascending=False),
    use_container_width=True
)
