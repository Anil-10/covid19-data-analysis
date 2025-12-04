"""
eda_analysis.py
---------------
EDA for COVID-19 Global Trends dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "covid_cleaned.csv"
VIZ  = Path(__file__).resolve().parents[1] / "visualizations"
VIZ.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)
TOP5 = ["USA","India","Brazil","UK","Germany"]


def load():
    df = pd.read_csv(DATA, parse_dates=["Date"])
    print(f"Dataset: {df.shape[0]} rows  |  Countries: {df['Country'].nunique()}")
    return df


def plot_global_daily_cases(df):
    global_daily = df.groupby("Date")["DailyCases"].sum().reset_index()
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.fill_between(global_daily["Date"], global_daily["DailyCases"] / 1e6,
                    alpha=0.4, color="#e74c3c")
    ax.plot(global_daily["Date"], global_daily["DailyCases"] / 1e6,
            color="#e74c3c", linewidth=1.5)
    ax.set_title("Global Daily COVID-19 Cases (Jan 2020 – Dec 2022)", fontsize=14, fontweight="bold")
    ax.set_ylabel("Daily Cases (Millions)")
    ax.set_xlabel("Date")
    plt.tight_layout()
    fig.savefig(VIZ / "01_global_daily_cases.png", dpi=150)
    plt.close()
    print("Saved: 01_global_daily_cases.png")


def plot_top5_cases(df):
    latest = df.groupby("Country")["TotalCases"].max().sort_values(ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(11, 5))
    colors = ["#e74c3c","#e67e22","#f1c40f","#2ecc71","#3498db",
              "#9b59b6","#1abc9c","#e91e63","#ff5722","#607d8b"]
    ax.barh(latest.index, latest.values / 1e6, color=colors)
    ax.set_title("Top 10 Countries by Total COVID-19 Cases", fontsize=13, fontweight="bold")
    ax.set_xlabel("Total Cases (Millions)")
    for i, v in enumerate(latest.values):
        ax.text(v/1e6 + 0.1, i, f"{v/1e6:.1f}M", va="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(VIZ / "02_top10_total_cases.png", dpi=150)
    plt.close()
    print("Saved: 02_top10_total_cases.png")


def plot_cases_per_million(df):
    latest = df.groupby("Country").last().reset_index()
    latest = latest.nlargest(10, "CasesPerMillion")
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.barh(latest["Country"], latest["CasesPerMillion"] / 1000,
            color=sns.color_palette("Reds_r", 10))
    ax.set_title("Top 10: Cases per Million Population (Adjusted)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Cases per Thousand Population")
    plt.tight_layout()
    fig.savefig(VIZ / "03_cases_per_million.png", dpi=150)
    plt.close()
    print("Saved: 03_cases_per_million.png")


def plot_vaccination_progress(df):
    top5_latest = df[df["Country"].isin(TOP5)].groupby(["Country","Date"])["VaccinationPct"].max()
    top5_df = top5_latest.reset_index()

    fig, ax = plt.subplots(figsize=(14, 6))
    palette = sns.color_palette("Set2", len(TOP5))
    for i, country in enumerate(TOP5):
        data = top5_df[top5_df["Country"] == country]
        ax.plot(data["Date"], data["VaccinationPct"],
                label=country, color=palette[i], linewidth=2)
    ax.axvline(pd.Timestamp("2021-01-01"), color="gray", linestyle="--", alpha=0.6, label="Vax Rollout Start")
    ax.set_title("Vaccination Progress (% Population) — Top 5 Countries", fontsize=13, fontweight="bold")
    ax.set_ylabel("Population Vaccinated (%)")
    ax.set_xlabel("Date")
    ax.legend()
    plt.tight_layout()
    fig.savefig(VIZ / "04_vaccination_progress.png", dpi=150)
    plt.close()
    print("Saved: 04_vaccination_progress.png")


def plot_cfr_trend(df):
    latest = df.groupby("Country").last().reset_index()
    latest = latest.nlargest(12, "TotalCases")
    fig, ax = plt.subplots(figsize=(11, 5))
    colors = ["#e74c3c" if v > 2 else "#f39c12" if v > 1 else "#2ecc71" for v in latest["CaseFatalityRate"]]
    ax.barh(latest["Country"], latest["CaseFatalityRate"], color=colors)
    ax.set_title("Case Fatality Rate (%) — Top 12 Countries by Total Cases", fontsize=13, fontweight="bold")
    ax.set_xlabel("Case Fatality Rate (%)")
    ax.axvline(2, color="red", linestyle="--", alpha=0.5, label="High CFR threshold (2%)")
    ax.legend()
    for i, v in enumerate(latest["CaseFatalityRate"]):
        ax.text(v + 0.02, i, f"{v:.2f}%", va="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(VIZ / "05_case_fatality_rate.png", dpi=150)
    plt.close()
    print("Saved: 05_case_fatality_rate.png")


def plot_wave_analysis(df):
    wave_global = df.groupby("WaveLabel")["DailyCases"].sum().reset_index()
    wave_order = ["Wave 1 (Early 2020)","Wave 2 (Mid 2020)","Wave 3 (Early 2021)",
                  "Wave 4 (Mid 2021 Delta)","Wave 5 (Omicron 2022)"]
    wave_global["WaveLabel"] = pd.Categorical(wave_global["WaveLabel"], categories=wave_order, ordered=True)
    wave_global = wave_global.sort_values("WaveLabel")

    fig, ax = plt.subplots(figsize=(12, 5))
    bars = ax.bar(wave_global["WaveLabel"], wave_global["DailyCases"] / 1e9,
                  color=["#3498db","#e67e22","#e74c3c","#9b59b6","#1abc9c"])
    for bar, v in zip(bars, wave_global["DailyCases"]):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                f"{v/1e9:.2f}B", ha="center", fontsize=9, fontweight="bold")
    ax.set_title("Total Global Cases by Pandemic Wave", fontsize=13, fontweight="bold")
    ax.set_ylabel("Total Cases (Billions)")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    fig.savefig(VIZ / "06_wave_analysis.png", dpi=150)
    plt.close()
    print("Saved: 06_wave_analysis.png")


if __name__ == "__main__":
    df = load()
    print(f"Global total cases: {df.groupby('Country')['TotalCases'].max().sum():,}")
    plot_global_daily_cases(df)
    plot_top5_cases(df)
    plot_cases_per_million(df)
    plot_vaccination_progress(df)
    plot_cfr_trend(df)
    plot_wave_analysis(df)
    print("\nAll visualizations saved.")
