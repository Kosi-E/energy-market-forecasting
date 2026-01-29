# Energy Market Price Forecasting (EU)

## Project Overview
This project analyses and forecasts European electricity day-ahead prices using real public market data.
The focus is on building an end-to-end, reproducible data pipeline and applying time-series forecasting techniques.

---

## Data Sources
- Open Power System Data (OPSD)
- Hourly electricity prices and load data
- Market: Germany–Luxembourg (DE_LU)

---

## Project Stages

### 1. Data Ingestion
- Downloaded hourly OPSD time-series data
- Built a Python ingestion script to:
  - Handle CET/CEST timezone issues
  - Convert hourly data to daily aggregates
  - Load clean data into PostgreSQL

### 2. Data Storage
- PostgreSQL database: `energy_forecasting`
- Tables:
  - `prices_daily`
  - `demand_daily`

### 3. Exploratory SQL Analysis (current stage)
- Verified data integrity (row counts, date ranges)
- Identified negative electricity price days
- Analysed price volatility and seasonality
- Joined price and demand for multivariate analysis