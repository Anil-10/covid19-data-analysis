"""
data_cleaning.py
----------------
Cleans and enriches the COVID-19 global dataset.
Adds: CasesPerMillion, DeathsPerMillion, CaseFatalityRate, Month, Year, Wave labels.
"""

import pandas as pd
import numpy as np
from pathlib import Path

RAW   = Path(__file__).resolve().parents[1] / "data" / "raw"       / "covid_global.csv"
CLEAN = Path(__file__).resolve().parents[1] / "data" / "processed" / "covid_cleaned.csv"


def clean(df: pd.DataFrame) -> pd.DataFrame:
    print(f"Raw shape: {df.shape}")

    df["Date"] = pd.to_datetime(df["Date"])
    df = df.drop_duplicates(subset=["Country", "Date"])
    df = df.sort_values(["Country", "Date"]).reset_index(drop=True)

    # Per-million rates for fair cross-country comparison
    df["CasesPerMillion"]  = (df["TotalCases"]  / df["Population"] * 1_000_000).round(1)
    df["DeathsPerMillion"] = (df["TotalDeaths"] / df["Population"] * 1_000_000).round(1)

    # Case Fatality Rate (avoid div by zero)
    df["CaseFatalityRate"] = (
        df["TotalDeaths"] / df["TotalCases"].replace(0, np.nan) * 100
    ).round(3)

    df["Year"]      = df["Date"].dt.year
    df["Month"]     = df["Date"].dt.month
    df["MonthName"] = df["Date"].dt.strftime("%b")
    df["Quarter"]   = df["Date"].dt.quarter

    # Pandemic wave labels
    def wave_label(date):
        if date < pd.Timestamp("2020-07-01"):   return "Wave 1 (Early 2020)"
        elif date < pd.Timestamp("2021-01-01"): return "Wave 2 (Mid 2020)"
        elif date < pd.Timestamp("2021-07-01"): return "Wave 3 (Early 2021)"
        elif date < pd.Timestamp("2022-01-01"): return "Wave 4 (Mid 2021 Delta)"
        else:                                   return "Wave 5 (Omicron 2022)"
    df["WaveLabel"] = df["Date"].apply(wave_label)

    print(f"Cleaned shape: {df.shape}")
    print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"Countries: {df['Country'].nunique()}")
    return df


if __name__ == "__main__":
    df = pd.read_csv(RAW)
    df = clean(df)
    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN, index=False)
    print(f"Saved -> {CLEAN}")
