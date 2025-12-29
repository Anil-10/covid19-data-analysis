# 🦠 COVID-19 Global Data Analysis

> **A complete, industry-style public health analytics portfolio project**  
> Tracking pandemic waves, vaccination impact, and global mortality trends.

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.1-150458?logo=pandas)](https://pandas.pydata.org)
[![Plotly](https://img.shields.io/badge/Plotly-5.16-3F4F75?logo=plotly)](https://plotly.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)](https://streamlit.io)
[![SQL](https://img.shields.io/badge/SQL-8%20Queries-orange?logo=postgresql)](sql/covid_queries.sql)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 🎯 Business / Research Problem

COVID-19 has been one of the most significant global health crises of the 21st century. Public health agencies, governments, and researchers need data-driven tools to:

- Track pandemic wave progression across countries
- Measure vaccination campaign effectiveness
- Compare case fatality rates across different phases
- Inform future pandemic preparedness policies

**This project answers:**
- Which countries were hardest hit in absolute and per-capita terms?
- How did vaccination rollout correlate with declining mortality?
- Which pandemic wave was most deadly?
- What can the global data tell us about future preparedness?

---

## 📁 Project Structure

```
covid19-data-analysis/
│
├── data/
│   ├── raw/                       # Synthetic COVID-19 daily records (20 countries × 1095 days)
│   └── processed/                 # Cleaned dataset with rates, wave labels, derived features
│
├── notebooks/
│   └── covid_analysis.ipynb       # End-to-end Jupyter notebook
│
├── scripts/
│   ├── generate_data.py           # Synthetic data generator
│   ├── data_cleaning.py           # Preprocessing pipeline
│   └── eda_analysis.py            # EDA + 6 visualizations
│
├── sql/
│   └── covid_queries.sql          # 8 public health SQL queries
│
├── dashboard/
│   └── streamlit_app.py           # Interactive Streamlit dashboard
│
├── visualizations/                # Saved PNG charts
├── insights.md                    # Key findings and public health recommendations
├── requirements.txt
└── README.md
```

---

## 🔍 Key Insights

| # | Insight |
|---|---------|
| 1 | USA, India, Brazil account for ~50% of global cases |
| 2 | Omicron (Wave 5) had most cases but lowest CFR (~0.5%) |
| 3 | Vaccinations reduced global CFR by ~60% |
| 4 | High vaccination speed = faster recovery timeline |
| 5 | Delta wave (2021) was the deadliest per-case wave (CFR ~1.8%) |
| 6 | Early stringency measures reduced Wave 1 spread by 3–5× |

> Full analysis in [insights.md](insights.md)

---

## 📊 Visualizations

| Chart | Description |
|-------|-------------|
| `01_global_daily_cases.png` | Global daily case trend 2020–2022 |
| `02_top10_total_cases.png` | Top 10 countries by total cases |
| `03_cases_per_million.png` | Cases per million (population-adjusted) |
| `04_vaccination_progress.png` | Vaccination % progress — top 5 countries |
| `05_case_fatality_rate.png` | CFR comparison across top 12 countries |
| `06_wave_analysis.png` | Total cases by pandemic wave |

---

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| Pandas / NumPy | Data manipulation |
| Matplotlib / Seaborn | Static visualizations |
| Plotly | Interactive charts |
| Streamlit | Web dashboard |
| SQL (MySQL) | Epidemiological queries |
| Jupyter Notebook | End-to-end narrative |

---

## 🚀 Quick Start

```bash
git clone https://github.com/Anil-10/covid19-data-analysis.git
cd covid19-data-analysis
pip install -r requirements.txt
python scripts/generate_data.py
python scripts/data_cleaning.py
python scripts/eda_analysis.py
streamlit run dashboard/streamlit_app.py
```

---

## 👤 Author

**Anil** | Aspiring Data Analyst  
📧 anilsabavat512@gmail.com | 🔗 [GitHub](https://github.com/Anil-10)

*Dataset is synthetic, generated to simulate realistic COVID-19 trends for educational purposes.*
