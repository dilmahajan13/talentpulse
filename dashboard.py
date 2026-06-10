import streamlit as st
import pandas as pd

df = pd.read_csv("jobs.csv")

st.title("🚀 TalentPulse — Job Market Analytics")
st.subheader("A live data engineering pipeline dashboard")

st.markdown("### 📊 Pipeline Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Total Jobs", len(df))
col2.metric("Companies", df["company"].nunique())
col3.metric("Locations", df["location"].nunique())

st.markdown("### 📋 Job Listings")
st.dataframe(df)

st.markdown("### 📍 Jobs by Location")
location_count = df["location"].value_counts().head(10)
st.bar_chart(location_count)

st.markdown("### 💼 Work Type Distribution")
work_count = df["work_type"].value_counts()
st.bar_chart(work_count)