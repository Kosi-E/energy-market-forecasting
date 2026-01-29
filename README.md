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

### 3. Exploratory SQL Analysis 
- Verified data integrity (row counts, date ranges)
- Identified negative electricity price days
- Analysed price volatility and seasonality
- Joined price and demand for multivariate analysis


## Exploratory Data Analysis

### Daily Electricity Price (DE_LU)

This plot shows daily average day-ahead electricity prices for the Germany–Luxembourg market.
Prices exhibit high volatility and occasional negative values, highlighting the non-trivial
nature of energy price forecasting.

![Daily Electricity Price](figures/Daily_Electricity_Price_DE_LU.png)

---

### Average Electricity Price by Month

Monthly averages reveal clear seasonality, with higher prices in winter months and lower
prices in spring and summer. This motivates the inclusion of calendar-based features
(e.g. month, season indicators) in later modelling stages.

![Monthly Average Price](figures/Average_Electricity_Price_by_Month_DE_LU.png)
