"""
generate_data.py
----------------
Generates a realistic synthetic COVID-19 global trends dataset.
Covers 20 countries, Jan 2020 – Dec 2022, daily records.
Saves to data/raw/covid_global.csv
"""

import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(21)

COUNTRIES = {
    "USA":          {"pop": 331_000_000, "wave_scale": 1.0,  "vax_speed": 0.9},
    "India":        {"pop": 1_380_000_000,"wave_scale": 0.85, "vax_speed": 0.7},
    "Brazil":       {"pop": 214_000_000, "wave_scale": 0.80, "vax_speed": 0.75},
    "UK":           {"pop": 67_000_000,  "wave_scale": 0.75, "vax_speed": 1.0},
    "Germany":      {"pop": 83_000_000,  "wave_scale": 0.65, "vax_speed": 0.95},
    "France":       {"pop": 67_000_000,  "wave_scale": 0.70, "vax_speed": 0.90},
    "Italy":        {"pop": 60_000_000,  "wave_scale": 0.68, "vax_speed": 0.88},
    "Russia":       {"pop": 144_000_000, "wave_scale": 0.72, "vax_speed": 0.60},
    "Spain":        {"pop": 47_000_000,  "wave_scale": 0.66, "vax_speed": 0.87},
    "Mexico":       {"pop": 130_000_000, "wave_scale": 0.60, "vax_speed": 0.55},
    "Turkey":       {"pop": 85_000_000,  "wave_scale": 0.58, "vax_speed": 0.70},
    "Indonesia":    {"pop": 275_000_000, "wave_scale": 0.50, "vax_speed": 0.55},
    "Poland":       {"pop": 38_000_000,  "wave_scale": 0.55, "vax_speed": 0.65},
    "Argentina":    {"pop": 45_000_000,  "wave_scale": 0.60, "vax_speed": 0.75},
    "South Africa": {"pop": 60_000_000,  "wave_scale": 0.52, "vax_speed": 0.45},
    "Japan":        {"pop": 125_000_000, "wave_scale": 0.35, "vax_speed": 0.85},
    "South Korea":  {"pop": 52_000_000,  "wave_scale": 0.30, "vax_speed": 0.90},
    "Australia":    {"pop": 26_000_000,  "wave_scale": 0.25, "vax_speed": 0.92},
    "Canada":       {"pop": 38_000_000,  "wave_scale": 0.55, "vax_speed": 0.95},
    "Nigeria":      {"pop": 218_000_000, "wave_scale": 0.20, "vax_speed": 0.20},
}

dates = pd.date_range("2020-01-01", "2022-12-31", freq="D")
N_DAYS = len(dates)


def wave_pattern(n_days, scale, seed_offset=0):
    """Generate realistic COVID wave patterns using sine waves."""
    t = np.linspace(0, 12 * np.pi, n_days)
    wave = (
        0.5 * np.sin(t * 0.8 + seed_offset) +
        0.3 * np.sin(t * 1.5 + seed_offset + 1) +
        0.2 * np.sin(t * 3.0 + seed_offset + 2) +
        1.0
    )
    wave = np.clip(wave, 0, None)
    return wave * scale


def generate_country(country, params):
    pop = params["pop"]
    scale = params["wave_scale"]
    vax_speed = params["vax_speed"]
    seed = hash(country) % 1000

    waves = wave_pattern(N_DAYS, scale, seed_offset=seed * 0.1)
    base_cases = (pop * 0.0002 * waves).astype(int)
    daily_cases = np.clip(base_cases + np.random.normal(0, base_cases.std() * 0.1, N_DAYS), 0, None).astype(int)

    # CFR decreases over time as healthcare improves
    cfr = np.linspace(0.025, 0.008, N_DAYS)
    daily_deaths = np.clip((daily_cases * cfr + np.random.normal(0, 5, N_DAYS)).astype(int), 0, None)

    # Vaccinations start Jan 2021, ramp up by speed
    vax_start = 366  # day index for Jan 2021
    vax_daily = np.zeros(N_DAYS)
    vax_daily[vax_start:] = np.clip(
        np.linspace(0, pop * 0.003 * vax_speed, N_DAYS - vax_start) +
        np.random.normal(0, pop * 0.0001, N_DAYS - vax_start), 0, None
    )
    vax_daily = vax_daily.astype(int)

    total_cases  = np.cumsum(daily_cases)
    total_deaths = np.cumsum(daily_deaths)
    total_vax    = np.cumsum(vax_daily)

    pct_vax = np.clip(total_vax / pop * 100, 0, 100).round(2)
    stringency = np.clip(
        70 - 30 * pct_vax / 100 + np.random.normal(0, 5, N_DAYS), 0, 100
    ).round(1)

    df = pd.DataFrame({
        "Country":       country,
        "Date":          dates.strftime("%Y-%m-%d"),
        "Population":    pop,
        "DailyCases":    daily_cases,
        "DailyDeaths":   daily_deaths,
        "DailyVaccinations": vax_daily,
        "TotalCases":    total_cases,
        "TotalDeaths":   total_deaths,
        "TotalVaccinations": total_vax,
        "VaccinationPct": pct_vax,
        "StringencyIndex": stringency,
    })
    return df


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "data" / "raw" / "covid_global.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    all_dfs = [generate_country(c, p) for c, p in COUNTRIES.items()]
    df = pd.concat(all_dfs, ignore_index=True)
    df.to_csv(out, index=False)
    print(f"Saved: {out}  |  Rows: {len(df)}  |  Countries: {df['Country'].nunique()}")
    print(df.groupby("Country")["DailyCases"].max().sort_values(ascending=False).head(5))
