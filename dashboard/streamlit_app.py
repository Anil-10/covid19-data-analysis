"""
streamlit_app.py — COVID-19 Global Analysis Dashboard
Run: streamlit run dashboard/streamlit_app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="COVID-19 Dashboard", page_icon="🦠", layout="wide")

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "covid_cleaned.csv"

@st.cache_data
def load():
    df = pd.read_csv(DATA, parse_dates=["Date"])
    return df

df = load()

st.sidebar.title("🦠 COVID-19 Dashboard")
countries = st.sidebar.multiselect("Countries", sorted(df["Country"].unique()),
                                   default=["USA","India","Brazil","UK","Germany"])
years = st.sidebar.multiselect("Year", sorted(df["Year"].unique()), default=sorted(df["Year"].unique()))

mask = df["Country"].isin(countries) & df["Year"].isin(years)
filtered = df[mask]

st.title("🦠 COVID-19 Global Trends Dashboard")
st.markdown("**Jan 2020 – Dec 2022 | 20 Countries | Daily Epidemiological Data**")
st.markdown("---")

latest = filtered.groupby("Country").last().reset_index()
k1,k2,k3,k4 = st.columns(4)
k1.metric("Total Cases (Selected)", f"{latest['TotalCases'].sum()/1e6:.1f}M")
k2.metric("Total Deaths", f"{latest['TotalDeaths'].sum()/1e3:.0f}K")
k3.metric("Avg Vaccination %", f"{latest['VaccinationPct'].mean():.1f}%")
k4.metric("Avg CFR", f"{latest['CaseFatalityRate'].mean():.2f}%")

st.markdown("---")

# Daily cases trend
col1, col2 = st.columns([3,1])
with col1:
    daily_trend = filtered.groupby(["Date","Country"])["DailyCases"].sum().reset_index()
    fig = px.line(daily_trend, x="Date", y="DailyCases", color="Country",
                  title="Daily COVID-19 Cases Trend",
                  labels={"DailyCases":"Daily Cases"})
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(latest.nlargest(10,"TotalCases"), x="TotalCases", y="Country",
                 orientation="h", title="Total Cases",
                 color="TotalCases", color_continuous_scale="Reds")
    st.plotly_chart(fig, use_container_width=True)

# Vaccination vs CFR scatter
col3, col4 = st.columns(2)
with col3:
    fig = px.scatter(latest, x="VaccinationPct", y="CaseFatalityRate",
                     size="TotalCases", color="Country", hover_name="Country",
                     title="Vaccination % vs Case Fatality Rate",
                     labels={"VaccinationPct":"Population Vaccinated (%)","CaseFatalityRate":"CFR (%)"})
    st.plotly_chart(fig, use_container_width=True)

with col4:
    wave_data = filtered.groupby("WaveLabel")["DailyCases"].sum().reset_index()
    fig = px.bar(wave_data, x="WaveLabel", y="DailyCases",
                 title="Cases by Pandemic Wave",
                 color="DailyCases", color_continuous_scale="RdYlBu_r",
                 labels={"DailyCases":"Total Cases","WaveLabel":"Wave"})
    st.plotly_chart(fig, use_container_width=True)

# Vaccination timeline
vax_df = filtered.groupby(["Date","Country"])["VaccinationPct"].max().reset_index()
fig = px.line(vax_df, x="Date", y="VaccinationPct", color="Country",
              title="Vaccination Progress (% Population Covered)",
              labels={"VaccinationPct":"% Vaccinated"})
fig.add_vline(x=pd.Timestamp("2021-01-01"), line_dash="dash",
              annotation_text="Vaccine Rollout Start (Jan 2021)")
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.markdown("*Built with Python · Streamlit · Plotly | Public Health Analytics Portfolio — Anil*")
