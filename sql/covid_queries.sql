-- ============================================================
-- COVID-19 Global Data Analysis — SQL Query Workbook
-- Table: covid_global
-- ============================================================

-- ── 1. Global pandemic summary ───────────────────────────────────────────────
SELECT
    COUNT(DISTINCT Country)                        AS countries_tracked,
    MIN(Date)                                      AS start_date,
    MAX(Date)                                      AS end_date,
    SUM(DailyCases)                                AS global_total_cases,
    SUM(DailyDeaths)                               AS global_total_deaths,
    SUM(DailyVaccinations)                         AS global_total_vaccinations,
    ROUND(SUM(DailyDeaths)*100.0/NULLIF(SUM(DailyCases),0), 3) AS global_cfr_pct
FROM covid_global;


-- ── 2. Latest snapshot: top 10 countries by total cases ──────────────────────
SELECT
    Country, Population,
    MAX(TotalCases)          AS total_cases,
    MAX(TotalDeaths)         AS total_deaths,
    MAX(VaccinationPct)      AS vax_pct,
    ROUND(MAX(TotalCases)*1000000.0/Population, 0) AS cases_per_million,
    ROUND(MAX(TotalDeaths)*100.0/NULLIF(MAX(TotalCases),0), 3) AS cfr_pct
FROM covid_global
GROUP BY Country, Population
ORDER BY total_cases DESC
LIMIT 10;


-- ── 3. Monthly global trends ──────────────────────────────────────────────────
SELECT
    Year, Month,
    SUM(DailyCases)          AS monthly_cases,
    SUM(DailyDeaths)         AS monthly_deaths,
    SUM(DailyVaccinations)   AS monthly_vaccinations,
    ROUND(SUM(DailyDeaths)*100.0/NULLIF(SUM(DailyCases),0), 3) AS monthly_cfr
FROM covid_global
GROUP BY Year, Month
ORDER BY Year, Month;


-- ── 4. Vaccination progress by country ───────────────────────────────────────
SELECT
    Country,
    MAX(VaccinationPct)                             AS pct_vaccinated,
    MAX(TotalVaccinations)                          AS total_doses,
    CASE
        WHEN MAX(VaccinationPct) >= 70 THEN 'High (>=70%)'
        WHEN MAX(VaccinationPct) >= 40 THEN 'Moderate (40-70%)'
        ELSE 'Low (<40%)'
    END AS VaxCoverage
FROM covid_global
GROUP BY Country
ORDER BY pct_vaccinated DESC;


-- ── 5. Wave-by-wave comparison ────────────────────────────────────────────────
SELECT
    WaveLabel,
    SUM(DailyCases)                                AS wave_cases,
    SUM(DailyDeaths)                               AS wave_deaths,
    SUM(DailyVaccinations)                         AS wave_vaccinations,
    ROUND(SUM(DailyDeaths)*100.0/NULLIF(SUM(DailyCases),0), 3) AS wave_cfr
FROM covid_global
GROUP BY WaveLabel
ORDER BY MIN(Date);


-- ── 6. Countries with highest Case Fatality Rate ─────────────────────────────
SELECT
    Country,
    MAX(TotalCases)    AS total_cases,
    MAX(TotalDeaths)   AS total_deaths,
    ROUND(MAX(TotalDeaths)*100.0/NULLIF(MAX(TotalCases),0), 3) AS cfr_pct
FROM covid_global
GROUP BY Country
HAVING MAX(TotalCases) > 100000
ORDER BY cfr_pct DESC
LIMIT 10;


-- ── 7. Vaccination impact: CFR before and after rollout ──────────────────────
SELECT
    'Pre-Vaccination (2020)'  AS Period,
    SUM(DailyCases)           AS total_cases,
    SUM(DailyDeaths)          AS total_deaths,
    ROUND(SUM(DailyDeaths)*100.0/NULLIF(SUM(DailyCases),0), 3) AS cfr_pct
FROM covid_global WHERE Year = 2020
UNION ALL
SELECT
    'Vaccination Era (2021-22)' AS Period,
    SUM(DailyCases),
    SUM(DailyDeaths),
    ROUND(SUM(DailyDeaths)*100.0/NULLIF(SUM(DailyCases),0), 3)
FROM covid_global WHERE Year >= 2021;


-- ── 8. Peak daily cases by country ───────────────────────────────────────────
SELECT
    Country,
    MAX(DailyCases)    AS peak_daily_cases,
    MAX(DailyDeaths)   AS peak_daily_deaths
FROM covid_global
GROUP BY Country
ORDER BY peak_daily_cases DESC
LIMIT 10;
